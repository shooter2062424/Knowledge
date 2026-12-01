gold queries: 60 (48 semantic, 12 keyword); chunks: 9329; model: nvidia/nemotron-3.5-embed-1b

| config | kind | R@1 | R@5 | R@10 | MRR@10 | nDCG@10 | ms/query |
|---|---|---|---|---|---|---|---|
| BM25 bigram | all | 0.78 | 0.93 | 0.95 | 0.849 | 0.874 | 377 |
| BM25 bigram | semantic | 0.75 | 0.92 | 0.94 | 0.821 | 0.850 |  |
| BM25 bigram | keyword | 0.92 | 1.00 | 1.00 | 0.958 | 0.969 |  |
| BM25 jieba | all | 0.77 | 0.92 | 0.93 | 0.835 | 0.860 | 403 |
| BM25 jieba | semantic | 0.73 | 0.90 | 0.92 | 0.805 | 0.833 |  |
| BM25 jieba | keyword | 0.92 | 1.00 | 1.00 | 0.958 | 0.969 |  |
| Dense only | all | 0.93 | 1.00 | 1.00 | 0.961 | 0.971 | 4 |
| Dense only | semantic | 0.94 | 1.00 | 1.00 | 0.965 | 0.974 |  |
| Dense only | keyword | 0.92 | 1.00 | 1.00 | 0.944 | 0.958 |  |
| Hybrid 70/30 | all | 0.93 | 1.00 | 1.00 | 0.964 | 0.973 | 6 |
| Hybrid 70/30 | semantic | 0.92 | 1.00 | 1.00 | 0.955 | 0.967 |  |
| Hybrid 70/30 | keyword | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid 70/30 (jieba) | all | 0.95 | 1.00 | 1.00 | 0.967 | 0.975 | 6 |
| Hybrid 70/30 (jieba) | semantic | 0.94 | 1.00 | 1.00 | 0.958 | 0.969 |  |
| Hybrid 70/30 (jieba) | keyword | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| RRF k=60 | all | 0.95 | 0.98 | 1.00 | 0.961 | 0.970 | 6 |
| RRF k=60 | semantic | 0.94 | 0.98 | 1.00 | 0.951 | 0.963 |  |
| RRF k=60 | keyword | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Dense + rerank | all | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 | 1573 |
| Dense + rerank | semantic | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Dense + rerank | keyword | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid 70/30 + rerank | all | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 | 1768 |
| Hybrid 70/30 + rerank | semantic | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
| Hybrid 70/30 + rerank | keyword | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |  |
Traceback (most recent call last):
  File "C:\Users\shoot\project\Knowledge\scripts\knowledge\hybrid_search.py", line 660, in <module>
    main()
  File "C:\Users\shoot\project\Knowledge\scripts\knowledge\hybrid_search.py", line 656, in main
    run_eval(args)
  File "C:\Users\shoot\project\Knowledge\scripts\knowledge\hybrid_search.py", line 595, in run_eval
    res  = sr.notes(sr.rank(g["q"], **cfg), 20)
                    ^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\shoot\project\Knowledge\scripts\knowledge\hybrid_search.py", line 493, in rank
    return self._rerank(query, result, n_rerank) if use_rerank else result
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\shoot\project\Knowledge\scripts\knowledge\hybrid_search.py", line 512, in _rerank
    self.rcache[key] = rerank(query, [self.texts[i] for i, _ in head])
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\shoot\project\Knowledge\scripts\knowledge\hybrid_search.py", line 331, in rerank
    data = _post(RERANK_URL, {"model": RERANK_MODEL, "query": {"text": query[:EMBED_CHARS]},
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\shoot\project\Knowledge\scripts\knowledge\hybrid_search.py", line 275, in _post
    raise RuntimeError(f"{resp.status_code} {resp.text[:300]}")
RuntimeError: 422 {"error": {"message": "input rejected by content safety screening"}}
