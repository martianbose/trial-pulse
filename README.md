# TrialPulse

Open-source clinical-trial and target-intelligence workbench for severe conditions. Built to track investigational pipelines, status diffs, and ontology provenance—not for clinical diagnosis, treatment decisions, or medical advice.

## Overview

TrialPulse is a research toolkit that pulls public clinical-trial and drug-target data into dated snapshots you can compare over time. Instead of manually checking registries, it helps biomedical researchers spot when trials change status, update protocols, or open recruitment, and see which conditions share the same biological targets—all while leaving the original public records untouched.

It is built strictly for research triage and data tracking, not for diagnosing patients, guiding treatment, or giving medical advice.

### How It Works

1. **Pull public data:** Collects trial records from sources like ClinicalTrials.gov API v2 and stores them as immutable snapshots.
2. **Clean and connect:** Matches trial names against a 37-condition severe-disease catalog (plus a separate diabetes benchmark slice) and links them to target data from sources like Open Targets.
3. **Track changes:** Compares snapshots by trial ID (`nctId`) to flag what changed, and compresses the tables into fast, lightweight Parquet files (ZSTD).
4. **Explore safely:** Lets you browse results through read-only views or a Streamlit app, backed by automated `pytest` checks and CI workflows.

## Repository Contents

| Path | Role |
| :--- | :--- |
| `config/conditions.json` | Normalized 37-entry severe-condition catalog with explicit `related_ids` overlaps |
| `config/benchmarks/diabetes.json` | Isolated external benchmark slice (Type 1 and Type 2 diabetes) |
| `ingestion/` | Registry and API clients (such as ClinicalTrials.gov API v2) |
| `normalization/` | Schema models, alias deduplication, and `validate.py` catalog checks |
| `enrichment/` | External target and ontology joins (such as Open Targets GraphQL) |
| `analytics/` | Snapshot diffing, coverage summaries, and `compact_parquet.py` (ZSTD) |
| `ui/` | Read-only inspection helpers (`app.py`) and Streamlit explorer (`streamlit_app.py`) |
| `docs/` | Scope boundaries (`NON_CLINICAL_USE.md`), provenance, and taxonomy notes |
| `tests/` | Offline `pytest` suites for catalog validation, Parquet roundtrips, and viewer checks |
| `.github/workflows/` | CI gates (`snapshot.yml`) and one-time seed workflow (`ontology-seed.yml`) |
| `LICENSE` | MIT License |

## Where TrialPulse Fits

* **vs. ClinicalTrials.gov (API v2):** Uses the registry as the authoritative source and citation anchor, while adding versioned `nctId` diffs, explicit `related_ids` overlap checks, isolated external benchmarks, and ZSTD Parquet compaction.
* **vs. REDCap:** Does not collect patient surveys, e-consent, or longitudinal EDC records; instead tracks external investigational pipelines and cross-condition target context.
* **vs. Commercial Pharma CI (e.g., Cortellis, GlobalData, Evaluate):** Trades gated seats, forecasts, and proprietary analyst layers for inspectable Python pipelines, SHA-256 provenance manifests, and CI-verifiable snapshots.

> Research and informatics scope only: TrialPulse indexes investigational registry and target-association metadata to support triage and reproducibility—it does not diagnose, treat, prevent, or cure disease.
