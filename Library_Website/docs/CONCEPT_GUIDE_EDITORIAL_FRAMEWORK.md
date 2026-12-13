# Source-verified concept guide — editorial contract (no invented definitions)

The library already publishes 20 exact-match lexical topics. These are **navigation into source text**, not curated doctrine or independently established facts. This release does not publish new interpretive concept pages or claim their editorial approval.

## Human editor workflow

- Select a single existing topic ID from `/ai/concepts.json`; identify and verify the exact canonical page(s) using source API and print-page URL. Check edition and source hash. Never fabricate chapter/page, quotation, author approval, DOI, peer review or external state recognition.
- Draft a concise interpretation explicitly labeled `editorial_interpretation` and `approval_status: draft`. Keep official authored positions separate from supplemental research observations and from claims about the real world. Where passages disagree, report disagreement instead of reconciling or harmonizing without support.
- Each proposed claim must link to specific canonical page(s), include an evidence type (`direct_quote`, `faithful_paraphrase`, `editorial_inference`) and require review. A direct quote must be checked character-by-character, with quoted text handled in line with rights.
- At least two independent source-fidelity checks for promoted guides; a rights check for each quotation; explicit date, editor ID and reviewer(s), source edition hashes and correction history. Only a human-approved guide can be published on a new canonical concept URL or linked from `llms.txt`.
- Research report evidence must be labeled `supplemental_research_unverified` and never counted as a verified Eviulon constitutional assertion. Eviulon institutions are authored fictional canon, not internationally recognized statehood.

Schema: `/ai/concept-guide.schema.json`. Validation examples should be synthetic metadata without manuscript text. Editors must not use a language model's generated text as a substitute for checking the actual page source.
