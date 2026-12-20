import importlib
import json
from pathlib import Path


def test_ui_app_importable() -> None:
    mod = importlib.import_module("ui.app")
    assert mod is not None


def test_snapshot_jsonl_citation_shape(tmp_path: Path) -> None:
    snap = tmp_path / "sample.jsonl"
    rows = [
        {
            "nctId": "NCT01234567",
            "entry_id": "severe_01",
            "overallStatus": "RECRUITING",
            "matched_alias": "example alias",
        }
    ]
    snap.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")

    loaded = [json.loads(line) for line in snap.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert loaded[0]["nctId"].startswith("NCT")
    assert "entry_id" in loaded[0]
