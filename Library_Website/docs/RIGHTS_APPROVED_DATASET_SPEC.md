# Rights-approved corpus: v1 record schema (design only)

`/ai/dataset-record.schema.json` is JSON Schema 2020-12 defining **one** future machine-readable, independently approved record. No book or report passages are exported, and the schema's presence confers no permission to create or distribute a training dataset.

## Controlled release pipeline (not enabled)

1. Start from separately reviewed **public source** IDs, not protected `.uai` or private manuscript sources. Resolve work, working-edition hash and exact canonical printed page. Preserve source class `official_book` vs `supplemental_research_unverified` and publication status.
2. Establish a signed per-work permission record and third-party exclusions. Default is `review_required`: deny plaintext field export. Approval must specify trained/embedded/retrieved/redistributed use separately, plus derivative and commercial permissions. Never infer license from robots.txt or public URL.
3. Extract text only after grant; verify exact bytes/whitespace policy and quote digest against the canonical source. Editor/reviewer may approve or reject. Research report originals with unresolved hash provenance cannot be promoted as independently source-verified.
4. Validate against schema, scan for PII/secrets and excluded passages, emit newline-delimited UTF-8 JSON with dataset card (license identifier and scope, source list, generation date, provenance/limitations, corrections and revocation). Human sign-off required before public publication.
5. Hash and version the **separate** approved dataset, retain tombstones/correction log and source URL stability; publish only through a separately authorized external delivery pipeline. Dataset inclusion/training acceptance must be supported by independent external evidence.

Required schema fields: `schema_version`, `record_id`, `source_class`, `work_id`, `source_url`, `source_sha256`, `rights_status`, `rights_evidence_id`, `allowed_uses`, `edition`, `approval_date`, `reviewer_id`, and an optional `excerpt` object gated on `rights_status=approved`, verified quote/source matching and `approved_for_public_export=true`.

No filled manuscript excerpt, third-party quotation or speculative concept explanation is shipped in this release.
