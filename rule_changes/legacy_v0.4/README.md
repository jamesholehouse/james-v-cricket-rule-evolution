# Legacy v0.4 snapshot (kept for reference only)

Until 2026-12-11 every event carried a single `category`/`subtype` (taxonomy v0.4: NOVEL_EVENT, EXTERNAL_FORCE, ECONOMY, ENJOYMENT,
STRUCTURAL, SEMANTIC_WORDING, RELOCATION, UNCATEGORISED, NOT_A_CHANGE; plus RENUMBERING at Law level). That scheme mixed the form of a
change, its cause and data quality in one column. It was replaced by taxonomy v1.0 (three axes: form, driver, origin; see
`schema/taxonomy_v1.json`).

These files are the v0.4 outputs as they stood just before the change (rebuilt and checked identical to the committed versions):
`event_labels_all.csv`, `substantive_changes.csv`, `stated_cause_changes.csv`, `taxonomy_v0.json`. The full records table is in git history.
Nothing in the live pipeline reads them. The old labels also remain as the *input vocabulary* of the hand-written label modules
(`labels/p*, n*, q*`); `scripts/_taxonomy_v1.py` translates that vocabulary to the new axes when the labels are built. Verification reports
A-G in `verification/` and the older notes quote v0.4 category names.
