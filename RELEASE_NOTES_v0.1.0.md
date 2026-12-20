# TrialPulse v0.1.0

Initial reproducible clinical-trials intelligence workbench for severe conditions.

- Validated 37-entry condition catalog (`config/conditions.json`) with isolated diabetes benchmark (`config/benchmarks/diabetes.json`).
- Explicit setuptools flat-layout package discovery (`ingestion`, `normalization`, `enrichment`, `analytics`, `ui`).
- Research-scope positioning and read-only Streamlit explorer (`ui/streamlit_app.py`).
- Offline `pytest` gate and one-time `ontology-seed` workflow artifacts.
