# Data Provenance & Snapshot Rules
- Source: ClinicalTrials.gov REST API v2 (`/api/v2/studies`).
- External benchmark: Type 1 and Type 2 diabetes live in `config/benchmarks/diabetes.json`.
- Audit rules: Key diffs by `nctId`; record status changes separately from clinical efficacy.
