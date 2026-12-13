> Historical v3.14.15 rights-gated staging note. Superseded for official works by `/docs/OPEN_CORPUS_RELEASE_v3.14.16.md` and `/datasets/LICENSE-OPEN-USE.md`.

# v3.14.15 — Open knowledge and full-corpus distribution preparation

Release `v2026.11.20.3.14.15-OPEN-CORPUS-STAGING`. **Local preparation only; not deployed.** Eviulon owner's stated direction is maximal reach to humans and machine intelligences, no paywalls, no revenue restrictions. This document records distribution strategy rather than changing the existing copyright license or making complete-book downloads available on a live host.

## Current package outcome

- Private master includes **14 complete, unchanged Markdown manuscripts**, **14 original searchable paperback-interior PDFs**, **14 original EPUB files**, an exact-text `full_books.jsonl` (one record per work), per-format SHA-256 checksums, a 14-book review ledger and export procedure.
- Public root and public-safe GitHub source publish **only discovery metadata**, per-work pending status and a machine-readable ingestion-record schema (`/ai/open-corpus-status.json`, `/ai/open-corpus-record.schema.json`). The public website continues its existing canonical HTML reader; no full-book bulk download URLs are advertised prematurely.
- No manuscript exports, private `.uai` memory, and no source PDF/EPUB files are added to public ZIPs or GitHub. The public root remains non-GitHub-safe because its existing page JSON already contains authorized public text.
- No model training, external dataset submission, live site deployment, or rights confirmation is asserted. Books XIII and XIV remain rights/publication pending; all 14 require per-work clearance and retailer exclusivity checks before a new unrestricted book distribution license.

## Once rights are cleared

1. Get a written ownership/rights attestation for **each** authorized text edition and third-party excerpts. Check Amazon KDP Select and other exclusive digital contracts; do not assume public page readability makes bulk copying authorized.
2. Select clear reuse terms. A possible preference is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (permits commercial and noncommercial use with attribution), **only after approval**. If the owner prefers no attribution restrictions, consider CC0 after suitable legal review. Do not attach a CC license to work not controlled by the licensor.
3. Promote only approved book files from private staging into a separate public `/downloads/` catalog. Add per-book EPUB, Markdown and searchable PDF links; verify download headers, byte hashes and human mobile access.
4. Release a separate versioned, approved whole-book JSONL dataset with a Hugging Face dataset card, detailed source/provenance, exclusions, checksums, licensing and corrections. Consider Parquet conversion. Archive/mirror on other trusted repositories according to terms.
5. Submit sitemap and verify public crawling/search console access; perform independent model retrieval tests. Distinguish **possible training input** from **verified model training**.

## Sources of truth

The current manuscript source hash and paperback working-edition metadata remain controlling; the original 1,925 public print-page URLs are unchanged. The Markdown text is not re-annotated with invented print-page boundaries. Supplemental third-party research and private `.uai` artifacts are excluded from the corpus.
