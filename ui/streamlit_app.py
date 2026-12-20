from __future__ import annotations

from pathlib import Path

import streamlit as st

from analytics.coverage import summarize_snapshot
from ui.app import load_citations

st.set_page_config(page_title="TrialPulse (Research View)", layout="wide")
st.title("TrialPulse — Clinical Trials Explorer")
st.caption(
    "Research view only: investigational registry metadata and diffs—not medical advice or clinical care."
)

snapshot_dir = Path("data/snapshots")
files = sorted(snapshot_dir.glob("*.jsonl")) if snapshot_dir.exists() else []
if not files:
    st.info("No JSONL snapshots found under data/snapshots/. Run ingestion/fetch.py first.")
    st.stop()

selected = st.selectbox("Snapshot", files, format_func=lambda p: p.name)
summary = summarize_snapshot(selected)

col1, col2, col3 = st.columns(3)
col1.metric("Unique NCT Studies", summary.unique_studies)
col2.metric("Raw Rows", summary.raw_rows)
col3.metric("Duplicate Alias Hits", summary.duplicate_alias_hits)

citations = load_citations(selected, limit=200)
entries = sorted({c["entry_id"] for c in citations})
statuses = sorted({c["status"] for c in citations})

entry_filter = st.multiselect("Filter by entry_id", entries, default=entries)
status_filter = st.multiselect("Filter by overallStatus", statuses, default=statuses)

filtered = [
    c
    for c in citations
    if c["entry_id"] in entry_filter and c["status"] in status_filter
]
st.dataframe(filtered, use_container_width=True)
