import importlib
from pathlib import Path
import pyarrow as pa
import pyarrow.parquet as pq


def test_compact_parquet_module_importable() -> None:
    mod = importlib.import_module("analytics.compact_parquet")
    assert mod is not None


def test_zstd_parquet_roundtrip(tmp_path: Path) -> None:
    out_file = tmp_path / "compacted.parquet"
    table = pa.table(
        {
            "nct_id": ["NCT00000001", "NCT00000001"],
            "entry_id": ["cond_a", "cond_b"],
            "matched_alias": ["alias_one", "alias_two"],
        }
    )
    pq.write_table(table, out_file, compression="zstd")

    meta = pq.read_metadata(out_file)
    assert meta.row_group(0).column(0).compression == "ZSTD"

    roundtripped = pq.read_table(out_file)
    assert roundtripped.num_rows == 2
    assert roundtripped["nct_id"].to_pylist() == ["NCT00000001", "NCT00000001"]
