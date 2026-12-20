from pathlib import Path
from normalization.validate import load_and_validate_catalog

REPO_ROOT = Path(__file__).resolve().parents[1]

def test_conditions_catalog_has_37_valid_entries() -> None:
    catalog = load_and_validate_catalog(REPO_ROOT / "config" / "conditions.json")
    assert len(catalog.entries) == 37
    assert {e.query_strategy for e in catalog.entries} == {"condition", "intervention", "sub_cohort"}
