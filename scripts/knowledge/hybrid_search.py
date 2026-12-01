"""Hybrid search over the knowledge/ notes: BM25 + NVIDIA NIM embeddings + NIM reranker.

Pipeline per query:
    1. BM25 over CJK character bigrams (or jieba words) and Latin words.
    2. Dense retrieval with an NVIDIA NIM embedding model (cosine on L2-normalised vectors).
    3. Fusion: weighted sum of min-max normalised scores (default 0.7 dense + 0.3 BM25)
       or Reciprocal Rank Fusion.
    4. Optional re-ranking of the fused top candidates with the NIM reranker.

Subcommands:
    index    Chunk notes by heading and embed new/changed chunks (cached, incremental).
    search   Query the index and print the best notes.
    eval     Compare retrieval modes on a gold query set (Recall@k, MRR, nDCG@10, latency).

The API key is read from the NVIDIA_API_KEY environment variable, or from a git-ignored
``.env`` file in the repository root (line ``NVIDIA_API_KEY=nvapi-...``). Never commit it.

Examples:
    python scripts/knowledge/hybrid_search.py index
    python scripts/knowledge/hybrid_search.py search "KV cache 為什麼佔記憶體" --rerank
    python scripts/knowledge/hybrid_search.py eval --sweep
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import sys
import time
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import requests

REPO         = Path(__file__).resolve().parents[2]
KNOWLEDGE    = REPO / "knowledge"
DATA_DIR     = Path(__file__).resolve().parent / "data"
GOLD_DEFAULT = REPO / "research" / "knowledge-search" / "gold-queries.json"

EMBED_URL    = "https://integrate.api.nvidia.com/v1/embeddings"
RERANK_URL   = "https://ai.api.nvidia.com/v1/retrieval/nvidia/nemotron-3.5-rerank-8b/reranking"
RERANK_MODEL = "nvidia/nemotron-3.5-rerank-8b"
EMBED_MODELS = {"1b": "nvidia/nemotron-3.5-embed-1b", "8b": "nvidia/nemotron-3.5-embed-8b"}

MAX_CHUNK_CHARS = 1200  # split sections longer than this at paragraph boundaries
MIN_CHUNK_CHARS = 40    # drop tiny fragments
EMBED_CHARS     = 1500  # hard cap of characters sent to the embedding / rerank API

CJK_RUN   = re.compile(r"[㐀-鿿]+")
LATIN     = re.compile(r"[a-z0-9]+(?:[._\-][a-z0-9]+)*")
HEADING   = re.compile(r"^(#{1,3})\s+(.*)$")
MERMAID   = re.compile(r"```mermaid.*?```", re.S)


# --------------------------------------------------------------------------- config

def load_api_key() -> str:
    """Return the NVIDIA API key from the environment or the repo-root .env file.

    Returns:
        The API key string.

    Raises:
        SystemExit: If no key can be found.
    """
    key = os.environ.get("NVIDIA_API_KEY", "").strip()
    env = REPO / ".env"
    if not key and env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if line.startswith("NVIDIA_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not key:
        raise SystemExit("NVIDIA_API_KEY not set (env var or repo-root .env file).")
    return key


# --------------------------------------------------------------------------- chunking

@dataclass
class Chunk:
    """One searchable piece of a note.

    Attributes:
        path:    Repo-relative note path (forward slashes).
        heading: Heading trail of the chunk, e.g. "Title > Section".
        text:    Chunk text, prefixed with the heading trail for context.
        sha:     SHA-1 of ``text``, used as the embedding cache key.
    """

    path:    str
    heading: str
    text:    str
    sha:     str


def chunk_note(rel: str, raw: str) -> list[Chunk]:
    """Split a Markdown note into heading-based chunks with a context prefix.

    Mermaid blocks are dropped (diagram syntax is noise for retrieval). Each chunk starts with
    ``<note title> > <h2> > <h3>`` so that a section is searchable even without its parent title.

    Args:
        rel: Repo-relative path of the note.
        raw: Full Markdown text of the note.

    Returns:
        The list of chunks, in document order.
    """
    text    = MERMAID.sub("", raw)
    title   = ""
    trail   = ["", "", ""]
    buf:    list[str]        = []
    pieces: list[tuple[str, str]] = []

    def flush() -> None:
        """
        Emit the buffered section as one or more pieces.
        """
        body = "\n".join(buf).strip()
        buf.clear()
        if len(body) < MIN_CHUNK_CHARS:
            return
        head = " > ".join(h for h in [title, *trail[1:]] if h)
        paras, cur = body.split("\n\n"), ""
        for para in paras:
            if cur and len(cur) + len(para) > MAX_CHUNK_CHARS:
                pieces.append((head, cur))
                cur = ""
            cur = f"{cur}\n\n{para}" if cur else para
        if cur.strip():
            pieces.append((head, cur))

    in_fence = False
    for line in text.splitlines():
        if line.startswith("```"):
            in_fence = not in_fence
        m = None if in_fence else HEADING.match(line)
        if m:
            flush()
            level, name = len(m.group(1)), m.group(2).strip()
            if level == 1 and not title:
                title = name
            else:
                trail[level - 1] = name
                for deeper in range(level, 3):
                    trail[deeper] = ""
            continue
        buf.append(line)
    flush()

    chunks: list[Chunk] = []
    for head, body in pieces:
        full = f"{head}\n{body.strip()}" if head else body.strip()
        chunks.append(Chunk(rel, head, full, hashlib.sha1(full.encode("utf-8")).hexdigest()))
    return chunks


def load_chunks() -> list[Chunk]:
    """Chunk every Markdown note under knowledge/.

    Returns:
        All chunks of all notes, sorted by note path.
    """
    out: list[Chunk] = []
    for path in sorted(KNOWLEDGE.rglob("*.md")):
        rel = path.relative_to(REPO).as_posix()
        out.extend(chunk_note(rel, path.read_text(encoding="utf-8")))
    return out


# --------------------------------------------------------------------------- BM25

def tokenize(text: str, mode: str = "bigram") -> list[str]:
    """Tokenise mixed Chinese/English text for BM25.

    Args:
        text: Input text.
        mode: ``"bigram"`` for CJK character bigrams, ``"jieba"`` for jieba word segmentation.
            Latin words and numbers are kept as lower-case tokens in both modes.

    Returns:
        The token list.
    """
    text = text.lower()
    toks = LATIN.findall(text)
    if mode == "jieba":
        import jieba

        jieba.setLogLevel(60)
        for run in CJK_RUN.findall(text):
            toks.extend(w for w in jieba.lcut(run) if w.strip())
        return toks
    for run in CJK_RUN.findall(text):
        toks.extend([run] if len(run) == 1 else [run[i:i + 2] for i in range(len(run) - 1)])
    return toks


class BM25:
    """
    Okapi BM25 over pre-tokenised documents with an inverted index.
    """

    def __init__(self, docs: list[list[str]], k1: float = 1.5, b: float = 0.75) -> None:
        """Build the inverted index.

        Args:
            docs: One token list per document.
            k1:   Term-frequency saturation parameter.
            b:    Length-normalisation parameter.
        """
        self.n       = len(docs)
        self.k1      = k1
        self.b       = b
        self.lens    = np.array([len(d) for d in docs], dtype=np.float64)
        self.avg_len = float(self.lens.mean()) if self.n else 1.0
        post: dict[str, list[tuple[int, int]]] = defaultdict(list)
        for i, doc in enumerate(docs):
            counts: dict[str, int] = defaultdict(int)
            for tok in doc:
                counts[tok] += 1
            for tok, c in counts.items():
                post[tok].append((i, c))
        self.post = {t: (np.array([p[0] for p in v]), np.array([p[1] for p in v], dtype=np.float64))
                     for t, v in post.items()}

    def scores(self, query_tokens: list[str]) -> np.ndarray:
        """Score all documents for a query.

        Args:
            query_tokens: Tokenised query.

        Returns:
            Array of BM25 scores, one per document.
        """
        out = np.zeros(self.n)
        for tok in set(query_tokens):
            if tok not in self.post:
                continue
            idx, tf = self.post[tok]
            idf     = math.log(1 + (self.n - len(idx) + 0.5) / (len(idx) + 0.5))
            norm    = self.k1 * (1 - self.b + self.b * self.lens[idx] / self.avg_len)
            out[idx] += idf * tf * (self.k1 + 1) / (tf + norm)
        return out


# --------------------------------------------------------------------------- NIM API

def _post(url: str, body: dict, retries: int = 6) -> dict:
    """POST JSON to a NIM endpoint with backoff on 429 / 5xx.

    Args:
        url:     Endpoint URL.
        body:    JSON body.
        retries: Maximum number of attempts.

    Returns:
        The decoded JSON response.

    Raises:
        RuntimeError: If all attempts fail.
    """
    headers = {"Authorization": f"Bearer {load_api_key()}", "Accept": "application/json"}
    for attempt in range(retries):
        resp = requests.post(url, headers=headers, json=body, timeout=120)
        if resp.ok:
            return resp.json()
        if resp.status_code in (429, 500, 502, 503, 504):
            time.sleep(min(60, 2 ** attempt * 2))
            continue
        raise RuntimeError(f"{resp.status_code} {resp.text[:300]}")
    raise RuntimeError(f"gave up after {retries} attempts: {url}")


def embed(texts: list[str], model: str, input_type: str, batch: int = 32) -> np.ndarray:
    """Embed texts with a NIM embedding model.

    Args:
        texts:      Texts to embed.
        model:      Full NIM model id.
        input_type: ``"query"`` or ``"passage"`` (the model is asymmetric).
        batch:      Number of texts per request; halved automatically on a 400 error.

    Returns:
        Float32 matrix ``(len(texts), dim)``, rows L2-normalised.
    """
    rows: list[list[float]] = []
    dim = 2048 if "1b" in model else 4096
    i = 0
    while i < len(texts):
        part = [t[:EMBED_CHARS] for t in texts[i:i + batch]]
        try:
            data = _post(EMBED_URL, {"model": model, "input": part, "input_type": input_type,
                                     "encoding_format": "float", "truncate": "END"})
        except RuntimeError as exc:
            msg = str(exc)
            if msg.startswith("400") and batch > 1:
                batch = max(1, batch // 2)
                continue
            if msg.startswith("422"):
                # Content-safety screening rejected the request; isolate the offending text(s).
                if len(part) > 1:
                    batch = max(1, len(part) // 2)
                    continue
                print(f"  ! rejected by content screening, zero vector used: {part[0][:60]!r}", flush=True)
                rows.append([0.0] * dim)
                i += 1
                continue
            raise
        dim = len(data["data"][0]["embedding"])
        rows.extend(d["embedding"] for d in sorted(data["data"], key=lambda d: d["index"]))
        i += len(part)
    mat = np.asarray(rows, dtype=np.float32)
    return mat / np.maximum(np.linalg.norm(mat, axis=1, keepdims=True), 1e-9)


def rerank(query: str, passages: list[str]) -> list[float]:
    """Score passages against a query with the NIM reranker.

    Args:
        query:    The query text.
        passages: Candidate passages.

    Returns:
        One logit per passage, in the input order (higher is more relevant).
    """
    try:
        data = _post(RERANK_URL, {"model": RERANK_MODEL, "query": {"text": query[:EMBED_CHARS]},
                                  "passages": [{"text": p[:EMBED_CHARS]} for p in passages],
                                  "truncate": "END"})
    except RuntimeError as exc:
        if not str(exc).startswith("422"):
            raise
        # Content-safety screening rejected the request: bisect to isolate the offending passage.
        if len(passages) == 1:
            return [-1e9]
        mid = len(passages) // 2
        return rerank(query, passages[:mid]) + rerank(query, passages[mid:])
    out = [0.0] * len(passages)
    for r in data["rankings"]:
        out[r["index"]] = r["logit"]
    return out


# --------------------------------------------------------------------------- index

def index_paths(tag: str) -> tuple[Path, Path]:
    """Return the cache file paths for an embedding model tag.

    Args:
        tag: Short model tag (``"1b"`` or ``"8b"``).

    Returns:
        ``(embeddings .npy path, sha-list .json path)``.
    """
    return DATA_DIR / f"emb_{tag}.npy", DATA_DIR / f"emb_{tag}.json"


def build_index(tag: str, batch: int = 32) -> None:
    """Embed all chunks that are not yet cached for the given model.

    Args:
        tag:   Embedding model tag.
        batch: Texts per embedding request.
    """
    DATA_DIR.mkdir(exist_ok=True)
    chunks = load_chunks()
    npy, js = index_paths(tag)
    cache: dict[str, np.ndarray] = {}
    if npy.exists() and js.exists():
        old = np.load(npy)
        cache = {sha: old[i] for i, sha in enumerate(json.loads(js.read_text()))}
    todo = [c for c in dict.fromkeys(c.sha for c in chunks) if c not in cache]
    by_sha = {c.sha: c for c in chunks}
    print(f"chunks={len(chunks)} cached={len(cache)} to_embed={len(todo)}", flush=True)
    start = time.time()
    for i in range(0, len(todo), 256):
        part = todo[i:i + 256]
        vecs = embed([by_sha[s].text for s in part], EMBED_MODELS[tag], "passage", batch)
        cache.update(zip(part, vecs))
        # Save progress so a crash or rate-limit stop does not lose finished work.
        np.save(npy, np.stack(list(cache.values())).astype(np.float16))
        js.write_text(json.dumps(list(cache.keys())), encoding="utf-8")
        print(f"  embedded {min(i + 256, len(todo))}/{len(todo)}  {time.time() - start:.0f}s", flush=True)
    shas = list(dict.fromkeys(c.sha for c in chunks))
    np.save(npy, np.stack([cache[s] for s in shas]).astype(np.float16))
    js.write_text(json.dumps(shas), encoding="utf-8")
    print(f"saved {len(shas)} vectors -> {npy}")


# --------------------------------------------------------------------------- search

def minmax(values: np.ndarray) -> np.ndarray:
    """Min-max normalise an array to [0, 1].

    Args:
        values: Input scores.

    Returns:
        Normalised scores (all zeros when the range is empty).
    """
    lo, hi = float(values.min()), float(values.max())
    return (values - lo) / (hi - lo) if hi > lo else np.zeros_like(values)


class Searcher:
    """
    Loads chunks, embeddings and BM25 indexes and answers queries in several modes.
    """

    def __init__(self, tag: str = "1b") -> None:
        """Load the index for one embedding model.

        Args:
            tag: Embedding model tag whose cache to load.
        """
        self.tag    = tag
        self.chunks = load_chunks()
        npy, js     = index_paths(tag)
        self.emb: np.ndarray | None = None
        if npy.exists() and js.exists():
            row      = {sha: i for i, sha in enumerate(json.loads(js.read_text()))}
            matrix   = np.load(npy).astype(np.float32)
            self.emb = np.stack([matrix[row[c.sha]] for c in self.chunks])
        self.bm25: dict[str, BM25] = {}
        self.qcache: dict[str, np.ndarray]   = {}
        self.rcache: dict[tuple, list[float]] = {}
        self.texts = [c.text for c in self.chunks]
        self.lat: dict[str, list[float]] = {"embed": [], "rerank": []}

    def _bm25(self, tok: str) -> BM25:
        """
        Return (building on first use) the BM25 index for a tokenizer mode.
        """
        if tok not in self.bm25:
            self.bm25[tok] = BM25([tokenize(t, tok) for t in self.texts])
        return self.bm25[tok]

    def _qvec(self, query: str) -> np.ndarray:
        """
        Embed (with caching) one query string.
        """
        if query not in self.qcache:
            t0 = time.time()
            self.qcache[query] = embed([query], EMBED_MODELS[self.tag], "query")[0]
            self.lat["embed"].append((time.time() - t0) * 1000)
        return self.qcache[query]

    def scores(self, query: str, tok: str = "bigram") -> tuple[np.ndarray, np.ndarray | None]:
        """Compute BM25 and dense scores for every chunk.

        Args:
            query: Query text.
            tok:   BM25 tokenizer mode.

        Returns:
            ``(bm25 scores, dense scores or None when no embeddings are indexed)``.
        """
        sparse = self._bm25(tok).scores(tokenize(query, tok))
        dense  = None if self.emb is None else self.emb @ self._qvec(query)
        return sparse, dense

    def rank(self, query: str, mode: str = "hybrid", w_dense: float = 0.7, tok: str = "bigram",
             use_rerank: bool = False, n_cand: int = 100, n_rerank: int = 50) -> list[tuple[int, float]]:
        """Rank chunks for a query.

        Args:
            query:      Query text.
            mode:       ``bm25``, ``dense``, ``hybrid`` (weighted) or ``rrf``.
            w_dense:    Weight of the dense score in ``hybrid`` mode (BM25 gets ``1 - w_dense``).
            tok:        BM25 tokenizer mode.
            use_rerank: Re-rank the top ``n_rerank`` fused chunks with the NIM reranker.
            n_cand:     Candidates taken from each retriever before fusion.
            n_rerank:   Number of fused candidates sent to the reranker.

        Returns:
            ``(chunk index, score)`` pairs, best first.
        """
        sparse, dense = self.scores(query, tok)
        if mode == "bm25" or dense is None:
            fused = sparse
        elif mode == "dense":
            fused = dense
        else:
            top_s = np.argsort(-sparse)[:n_cand]
            top_d = np.argsort(-dense)[:n_cand]
            cand  = np.unique(np.concatenate([top_s, top_d]))
            if mode == "rrf":
                score = defaultdict(float)
                for order in (top_s, top_d):
                    for r, i in enumerate(order):
                        score[int(i)] += 1.0 / (60 + r + 1)
                ranked = sorted(score.items(), key=lambda kv: -kv[1])
                fused  = None
            else:
                mix    = w_dense * minmax(dense[cand]) + (1 - w_dense) * minmax(sparse[cand])
                ranked = sorted(zip(cand.tolist(), mix.tolist()), key=lambda kv: -kv[1])
                fused  = None
            if fused is None:
                result = [(int(i), float(s)) for i, s in ranked]
                return self._rerank(query, result, n_rerank) if use_rerank else result
        order  = np.argsort(-fused)[:max(n_cand, n_rerank)]
        result = [(int(i), float(fused[i])) for i in order]
        return self._rerank(query, result, n_rerank) if use_rerank else result

    def _rerank(self, query: str, ranked: list[tuple[int, float]], n: int) -> list[tuple[int, float]]:
        """Re-rank the top ``n`` of a ranking with the NIM reranker (cached).

        Args:
            query:  Query text.
            ranked: Fused ranking, best first.
            n:      Number of candidates to rerank; the rest keep their order below them.

        Returns:
            The re-ranked list.
        """
        head, tail = ranked[:n], ranked[n:]
        key = (query, tuple(i for i, _ in head))
        if key not in self.rcache:
            t0 = time.time()
            self.rcache[key] = rerank(query, [self.texts[i] for i, _ in head])
            self.lat["rerank"].append((time.time() - t0) * 1000)
        reranked = sorted(zip((i for i, _ in head), self.rcache[key]), key=lambda kv: -kv[1])
        return [(i, float(s)) for i, s in reranked] + tail

    def notes(self, ranked: list[tuple[int, float]], k: int = 10) -> list[tuple[str, str, float]]:
        """Collapse a chunk ranking to a note ranking (best chunk per note).

        Args:
            ranked: Chunk ranking, best first.
            k:      Number of notes to return.

        Returns:
            ``(path, heading of best chunk, score)`` tuples.
        """
        seen: dict[str, tuple[str, float]] = {}
        for i, s in ranked:
            c = self.chunks[i]
            if c.path not in seen:
                seen[c.path] = (c.heading, s)
            if len(seen) >= k:
                break
        return [(p, h, s) for p, (h, s) in seen.items()]


# --------------------------------------------------------------------------- eval

def metrics(ranks: list[int | None]) -> dict[str, float]:
    """Compute retrieval metrics from the rank of the single relevant note per query.

    Args:
        ranks: 1-based rank of the relevant note for each query, or None if not retrieved.

    Returns:
        Dict with Recall@1/5/10, MRR@10 and nDCG@10 (single relevant item, so DCG = 1/log2(r+1)).
    """
    n = len(ranks)

    def rec(k: int) -> float:
        """
        Fraction of queries whose relevant note is within the top k.
        """
        return sum(1 for r in ranks if r is not None and r <= k) / n

    mrr  = sum(1 / r for r in ranks if r is not None and r <= 10) / n
    ndcg = sum(1 / math.log2(r + 1) for r in ranks if r is not None and r <= 10) / n
    return {"R@1": rec(1), "R@5": rec(5), "R@10": rec(10), "MRR@10": mrr, "nDCG@10": ndcg}


def run_eval(args: argparse.Namespace) -> None:
    """Evaluate several retrieval configurations on the gold query set and print a table.

    Args:
        args: Parsed CLI arguments (gold path, model tag, sweep flag).
    """
    gold = json.loads(Path(args.gold).read_text(encoding="utf-8"))
    sr   = Searcher(args.model)
    if sr.emb is None:
        raise SystemExit("No embeddings: run the index subcommand first.")
    configs = [
        ("BM25 bigram",              dict(mode="bm25", tok="bigram")),
        ("BM25 jieba",               dict(mode="bm25", tok="jieba")),
        ("Dense only",               dict(mode="dense")),
        ("Hybrid 70/30",             dict(mode="hybrid", w_dense=0.7)),
        ("Hybrid 70/30 (jieba)",     dict(mode="hybrid", w_dense=0.7, tok="jieba")),
        ("RRF k=60",                 dict(mode="rrf")),
    ]
    if not args.no_rerank:
        configs += [
            ("Dense + rerank",        dict(mode="dense",  use_rerank=True)),
            ("Hybrid 70/30 + rerank", dict(mode="hybrid", w_dense=0.7, use_rerank=True)),
            ("RRF + rerank",          dict(mode="rrf",    use_rerank=True)),
        ]
    if args.sweep:
        configs += [(f"Hybrid dense={w:.1f}", dict(mode="hybrid", w_dense=w)) for w in (0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 0.9, 1.0)]
    kinds = sorted({g["kind"] for g in gold})
    counts = ", ".join(f"{sum(g['kind'] == k for g in gold)} {k}" for k in kinds)
    print(f"gold queries: {len(gold)} ({counts}); chunks: {len(sr.chunks)}; model: {EMBED_MODELS[args.model]}" + chr(10))
    # Warm the caches first so the ms/query column measures local compute only.
    for tok in ("bigram", "jieba"):
        sr._bm25(tok)
    for g in gold:
        sr._qvec(g["q"])
    print("| config | kind | R@1 | R@5 | R@10 | MRR@10 | nDCG@10 | local ms/query |")
    print("|---|---|---|---|---|---|---|---|")
    misses: dict[str, list[str]] = {}
    for name, cfg in configs:
        ranks: dict[str, list[int | None]] = {"all": [], **{k: [] for k in kinds}}
        t0 = time.time()
        for g in gold:
            res  = sr.notes(sr.rank(g["q"], **cfg), 20)
            paths = [p for p, _, _ in res]
            r = paths.index(g["path"]) + 1 if g["path"] in paths else None
            ranks["all"].append(r)
            ranks[g["kind"]].append(r)
            if r is None or r > 10:
                misses.setdefault(name, []).append(g["q"])
        ms = (time.time() - t0) / len(gold) * 1000
        for kind in ("all", *kinds):
            if not ranks[kind]:
                continue
            m = metrics(ranks[kind])
            tail = f"{ms:.0f}" if kind == "all" else ""
            print(f"| {name} | {kind} | {m['R@1']:.2f} | {m['R@5']:.2f} | {m['R@10']:.2f} | {m['MRR@10']:.3f} | {m['nDCG@10']:.3f} | {tail} |", flush=True)
    def avg(xs: list[float]) -> str:
        """
        Format the mean of a latency list in milliseconds.

        Args:
            xs: Latencies in milliseconds.

        Returns:
            A short human-readable string.
        """
        return f"{sum(xs) / len(xs):.0f} ms (n={len(xs)})" if xs else "n/a"

    print(chr(10) + f"Cold network latency per query: embedding {avg(sr.lat['embed'])}, rerank of 50 passages {avg(sr.lat['rerank'])}.")
    print("The local ms/query column excludes network time (query embeddings and rerank results are cached).")
    for name, qs in misses.items():
        if "rerank" in name and "Hybrid" in name:
            print(f"\nMisses for {name} (not in top 10): {len(qs)}")
            for q in qs:
                print("  -", q)


# --------------------------------------------------------------------------- CLI

def main() -> None:
    """
    Command-line entry point.
    """
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap  = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("index", help="embed new/changed chunks")
    p.add_argument("--model", choices=EMBED_MODELS, default="1b")
    p.add_argument("--batch", type=int, default=32)

    p = sub.add_parser("search", help="query the knowledge base")
    p.add_argument("query")
    p.add_argument("-k", type=int, default=8)
    p.add_argument("--model", choices=EMBED_MODELS, default="1b")
    p.add_argument("--mode", choices=["bm25", "dense", "hybrid", "rrf"], default="hybrid")
    p.add_argument("--w-dense", type=float, default=0.7, help="dense weight in hybrid mode (BM25 gets 1 - w)")
    p.add_argument("--rerank", action="store_true", help="re-rank the top 50 with the NIM reranker")

    p = sub.add_parser("eval", help="compare retrieval modes on a gold set")
    p.add_argument("--gold", default=str(GOLD_DEFAULT))
    p.add_argument("--model", choices=EMBED_MODELS, default="1b")
    p.add_argument("--sweep", action="store_true", help="also sweep the dense weight 0..1")
    p.add_argument("--no-rerank", action="store_true", help="skip reranker configs (saves API calls)")

    args = ap.parse_args()
    if args.cmd == "index":
        build_index(args.model, args.batch)
    elif args.cmd == "search":
        sr = Searcher(args.model)
        ranked = sr.rank(args.query, mode=args.mode, w_dense=args.w_dense, use_rerank=args.rerank)
        for i, (path, head, score) in enumerate(sr.notes(ranked, args.k), 1):
            print(f"{i:>2}. {score:8.3f}  {path}\n      {head}")
    else:
        run_eval(args)


if __name__ == "__main__":
    main()
