from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator

ALLOWED_STRATEGIES = Literal["condition", "intervention", "sub_cohort"]


class CatalogEntry(BaseModel):
    id: str = Field(min_length=1)
    canonical_name: str = Field(min_length=1)
    category: str = Field(min_length=1)
    query_strategy: ALLOWED_STRATEGIES
    related_ids: list[str] = Field(default_factory=list)
    aliases: list[str] = Field(min_length=1)

    @field_validator("id")
    @classmethod
    def validate_slug(cls, value: str) -> str:
        if value != value.lower() or not value.replace("_", "").isalnum():
            raise ValueError(f"Invalid id slug: {value!r}")
        return value


class ConditionCatalog(BaseModel):
    schema_version: str = Field(min_length=1)
    ontology_resolution: dict[str, object]
    entries: list[CatalogEntry] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_ids_and_links(self) -> "ConditionCatalog":
        ids = [e.id for e in self.entries]
        seen: set[str] = set()
        dups: list[str] = []
        for eid in ids:
            if eid in seen:
                dups.append(eid)
            seen.add(eid)
        if dups:
            raise ValueError(f"Duplicate entry IDs: {sorted(set(dups))}")
        broken = [
            f"{e.id} -> {t}"
            for e in self.entries
            for t in e.related_ids
            if t == e.id or t not in seen
        ]
        if broken:
            raise ValueError(f"Invalid related_ids links: {sorted(set(broken))}")
        return self


def load_and_validate_catalog(path: Path) -> ConditionCatalog:
    return ConditionCatalog.model_validate(json.loads(path.read_text(encoding="utf-8")))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--registry", type=Path, default=Path("config/conditions.json"))
    args = parser.parse_args(argv)
    try:
        cat = load_and_validate_catalog(args.registry)
    except Exception as exc:
        print(f"CATALOG VALIDATION FAILED: {exc}", file=sys.stderr)
        return 1
    print(f"OK: {len(cat.entries)} entries validated (schema {cat.schema_version})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
