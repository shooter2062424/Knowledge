"""Property tests for the image helpers in scripts/media/extract_images.py."""
from __future__ import annotations

import os
from pathlib import Path

import pytest
from hypothesis import given, strategies as st
from PIL import Image

import extract_images as ei

COLOR = st.tuples(st.integers(0, 255), st.integers(0, 255), st.integers(0, 255))
SIZES = st.tuples(st.integers(1, 1800), st.integers(1, 60))


@given(size=SIZES, color=COLOR, name=st.from_regex(r"[a-z]{1,8}", fullmatch=True))
def test_save_compressed_rgb_respects_width_and_size(
    size: tuple[int, int], color: tuple[int, int, int], name: str, tmp_path_factory: pytest.TempPathFactory
) -> None:
    """RGB images become JPEGs no wider than the cap, with the aspect ratio kept and a small file."""
    width, height = size
    base = str(tmp_path_factory.mktemp("img") / name)
    out  = ei.save_compressed(Image.new("RGB", size, color), base)

    assert out == base + ".jpg" and os.path.exists(out)
    assert os.path.getsize(out) <= ei.MAX_BYTES
    with Image.open(out) as saved:
        assert saved.width == min(width, ei.MAX_WIDTH)
        if width > ei.MAX_WIDTH:
            assert abs(saved.height - round(height * ei.MAX_WIDTH / width)) <= 1


@given(size=SIZES, color=COLOR, alpha=st.integers(0, 254))
def test_save_compressed_keeps_transparency_as_png(
    size: tuple[int, int], color: tuple[int, int, int], alpha: int, tmp_path_factory: pytest.TempPathFactory
) -> None:
    """Images with an alpha channel stay PNG so transparency survives."""
    base = str(tmp_path_factory.mktemp("img") / "a")
    out  = ei.save_compressed(Image.new("RGBA", size, (*color, alpha)), base)
    assert out == base + ".png"
    with Image.open(out) as saved:
        assert saved.mode in ("RGBA", "LA", "P")
        assert saved.width == min(size[0], ei.MAX_WIDTH)


@given(size=SIZES, color=COLOR)
def test_shrink_image_writes_into_out_dir_with_same_stem(
    size: tuple[int, int], color: tuple[int, int, int], tmp_path_factory: pytest.TempPathFactory
) -> None:
    """shrink_image creates the output folder and keeps the source file stem."""
    work = tmp_path_factory.mktemp("shrink")
    src  = work / "figure.png"
    Image.new("RGB", size, color).save(src)
    out_dir = work / "nested" / "out"

    out = Path(ei.shrink_image(str(src), str(out_dir)))
    assert out.parent == out_dir and out.stem == "figure"
    assert out.exists() and out.stat().st_size <= ei.MAX_BYTES
    with Image.open(out) as saved:
        assert saved.width <= ei.MAX_WIDTH


@given(size=SIZES, color=COLOR)
def test_shrink_is_stable_on_already_small_images(
    size: tuple[int, int], color: tuple[int, int, int], tmp_path_factory: pytest.TempPathFactory
) -> None:
    """Shrinking twice never changes dimensions after the first pass."""
    work = tmp_path_factory.mktemp("twice")
    src  = work / "f.png"
    Image.new("RGB", size, color).save(src)
    first  = Path(ei.shrink_image(str(src), str(work / "one")))
    second = Path(ei.shrink_image(str(first), str(work / "two")))
    with Image.open(first) as a, Image.open(second) as b:
        assert a.size == b.size
