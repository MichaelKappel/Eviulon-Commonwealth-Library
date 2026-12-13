# v3.14.14 — AI ingestion readiness (local package, not a deployment)

Release: `v2026.11.20.3.14.14-AI-INGESTION-READINESS`. This is a rights-constrained machine discovery and verification **framework**, not evidence of external crawling, index inclusion, model retrieval, dataset adoption, or training. Versioned machine-readable metadata is available under `/ai/` and source evidence remains at existing canonical book/report URLs. No published manuscript, page text or source-provenance records were changed.

## Targets and boundaries

1. **Public discovery:** Verify site routing, canonical 1,925 printed pages, 210 supplemental report landings and 1,553 report sections, 20 lexical topics, source registry, 18 sitemap XML files, read-only OpenAPI/MCP/AG-UI metadata, `robots.txt`, `llms.txt`, and discovery attestation. HTML is readable without Javascript; HTTP paths and caching must be checked on the actual host after deployment.
2. **Crawlers:** The existing wildcard `User-agent: *` policy permits ordinary public crawling but does not grant copyright, training, bulk redistribution or access to protected paths. Hosting/CDN/WAF decisions override practical reachability. User-agent strings alone do **not** authenticate bots; verify addresses with each operator's published techniques. See `CRAWLER_AND_HOST_VERIFICATION.md`.
3. **Rights:** Public reading/retrieval/citation is not permission to distribute a model training corpus. The website exposes *individual public HTML pages*, but no complete machine-learning training dataset is newly released. Training-specific rights remain unresolved until written authorization and third-party/retailer review: `RETRIEVAL_VS_TRAINING_RIGHTS.md`.
4. **Search:** Use ownership-verified Google Search Console and Bing Webmaster Tools to collect per-URL sitemap/index status, not to claim a ranking guarantee. See `SEARCH_ENGINE_VERIFICATION_RUNBOOK.md`.
5. **Data contract:** `/ai/dataset-record.schema.json` defines future rights-approved record validation; there are **zero approved text-training rows in this release**. A dataset card, license evidence, source checksums, content exclusion and corrections are required before any export. See `RIGHTS_APPROVED_DATASET_SPEC.md`.
6. **Concept guidance:** Human editorial sign-off, literal page matches, clear separation of authorial canon from supplemental and independently verified facts. `CONCEPT_GUIDE_EDITORIAL_FRAMEWORK.md` and `/ai/concept-guide.schema.json` define schema and approval gates only; no unsourced concept interpretations are published.
7. **Independent AI agents:** The question protocol is ready, but no third-party agent runs or model behavior claims are made. Record actual URLs retrieved, canonical quotes, contradictory evidence and reviewers: `REAL_AGENT_RETRIEVAL_EVALUATION.md`.
8. **Dashboard:** Treat local hash integrity, live site access, authenticated bot requests, indexing, retrieval, dataset acceptance and confirmed training as **separate independent statuses**. A local pass must never automatically populate higher evidence levels. See `INGESTION_EVIDENCE_DASHBOARD.md`, `/ai/ingestion-evidence.schema.json`.

## Verification, privacy and controlled rollout

- `python3 tools/test_ingestion_readiness.py` validates static policies, schemas, cross-links and absence of training approval.
- `python3 tools/ingestion_endpoint_audit.py --root .` audits local static surfaces and generates private machine-readable evidence when `--out` points **outside** the web root.
- `python3 tools/ingestion_endpoint_audit.py --base-url https://library.eviulon.com --out <private-path>` is a **read-only optional post-deploy** host check. It cannot prove real bot identity, CDN inclusion, IndexNow submission, ownership verification, model training, or citations. Do not run active probing or submission against the live site without owner decision.
- The full 15-stage QA, 5,105 source-file integrity checks, 260 protected `.uai` hashes, and public/private cross-ZIP content parity are blocking gates before distribution.
- **Do not** copy private `.uai`, original manuscript PDFs, full book/report JSON, licensed excerpts, research originals, secret keys, private model-evaluation gold, or runtime logs into public GitHub. Keep credentials and bot logs outside the web root.

## Machine-readable endpoints

`/ai/ingestion-readiness.json` — status and resource pointers (metadata only); `/ai/dataset-record.schema.json` — future rights-approved excerpt record schema; `/ai/concept-guide.schema.json` — editorial interpretation gate; `/ai/ingestion-evidence.schema.json` — evidence dashboard event contract. These schemas are not corpus exports.

## Sources for operator controls (accessed for this release 2026-11-20)

- OpenAI crawler guidance: https://platform.openai.com/docs/bots
- Anthropic crawler guidance: https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
- Google common crawler/Google-Extended: https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers
- Google sitemaps: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
- Bing ownership: https://www.bing.com/webmasters/help/add-and-verify-site-12184f8b
- Bing sitemaps: https://www.bing.com/webmasters/help/sitemaps-3b5cf6ed
- Common Crawl CCBot: https://www.commoncrawl.org/ccbot

These external URLs identify vendor guidance, not endorsements or proof of a successful vendor action. Recheck current vendor documentation during deployment.
