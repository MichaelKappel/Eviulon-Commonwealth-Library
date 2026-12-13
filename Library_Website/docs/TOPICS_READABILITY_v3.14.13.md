# v3.14.13 — Readable, responsive topic directory

The Topics directory now has a dedicated four/three/two/one-column responsive layout driven by available width rather than the 56px print-page tile grid. Topic names and official/supplemental counts have separated semantic spans, readable spacing, clear keyboard focus and reduced-motion handling. Detailed topic evidence lists have clearer source links and snippet spacing. All 20 canonical topic URLs and the source-exact matching rules remain unchanged.

The fix changes both the dynamic PHP path and all prebuilt topic snapshots, with an updated CSS cache key. Because the shared header changes, all 3,702 canonical reading HTML snapshots are regenerated. No original books, printed-page records, supplemental research records, protected `.uai` memories, or source PDFs are edited. The GitHub source ZIP still excludes bulk manuscript/page text, bounded topic snippets and all private files.

**Deployment note:** This is a packaged release only, not a live-site deployment or independently verified search/training outcome. Existing v3.14.12 QA history is retained as prior-release evidence, not silently carried forward as v3.14.13 attestation.
