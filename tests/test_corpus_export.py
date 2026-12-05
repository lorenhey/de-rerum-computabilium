"""Verify all 20 historical reconstructions and exported trace data."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from de_rerum_computabilium.cli import RECONSTRUCTIONS
from scripts.export_traces import build_traces_payload


def test_all_twenty_reconstructions_export_cleanly():
    payload = build_traces_payload()
    assert payload["count"] == 20
    exported_ids = {entry["id"] for entry in payload["reconstructions"]}
    assert exported_ids == set(RECONSTRUCTIONS.keys())
    for entry in payload["reconstructions"]:
        assert entry["step_count"] == len(entry["steps"])
        assert entry["step_count"] > 0
        assert entry["total_cost"] >= 0


def test_static_traces_json_is_synchronized():
    traces_path = ROOT / "docs" / "assets" / "traces.json"
    assert traces_path.exists()
    on_disk = json.loads(traces_path.read_text(encoding="utf-8"))
    fresh = build_traces_payload()
    assert on_disk == fresh
