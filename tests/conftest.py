"""Shared pytest setup: make every script directory importable and tune Hypothesis."""
from __future__ import annotations

import sys
from pathlib import Path

from hypothesis import HealthCheck, settings

ROOT = Path(__file__).resolve().parent.parent

for _sub in ("knowledge", "market", "media", "youtube"):
    sys.path.insert(0, str(ROOT / "scripts" / _sub))

# Disk and image tests are slow per example, so there is no deadline.
settings.register_profile(
    "knowledge",
    max_examples=100,
    deadline=None,
    suppress_health_check=[HealthCheck.function_scoped_fixture, HealthCheck.too_slow],
)
settings.load_profile("knowledge")
