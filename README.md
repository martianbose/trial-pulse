# TrialPulse

Open-source clinical-trial and target-intelligence workbench for severe conditions. Built to track investigational pipelines, status diffs, and ontology provenance—not for clinical diagnosis, treatment decisions, or medical advice.

## Where TrialPulse Fits

TrialPulse is a reproducible, open-source research intelligence workbench—not a replacement for primary registries, clinical data capture, or enterprise analyst terminals. It sits between raw public feeds and downstream lab decisions so teams can audit **how** trial landscapes shift before committing grant, protocol, or literature-review effort.

* **vs. ClinicalTrials.gov (API v2):** Uses the registry as the authoritative source and citation anchor, while adding versioned `nctId` diffs, explicit `related_ids` overlap checks, isolated external benchmarks (such as diabetes), and ZSTD Parquet compaction.
* **vs. REDCap:** Does not collect patient surveys, e-consent, or longitudinal EDC records; instead tracks external investigational pipelines and cross-condition target context.
* **vs. Commercial Pharma CI (e.g., Cortellis, GlobalData, Evaluate):** Trades gated seats, forecasts, and proprietary analyst layers for inspectable Python pipelines, SHA-256 provenance manifests, and CI-verifiable snapshots.

> Research and informatics scope only: TrialPulse indexes investigational registry and target-association metadata to support triage and reproducibility—it does not diagnose, treat, prevent, or cure disease.
