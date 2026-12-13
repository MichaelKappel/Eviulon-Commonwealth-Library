# Ingestion telemetry and evidence dashboard contract v1.0

**No live data in this release.** This is a schema and computation contract for an owner-controlled dashboard; telemetry must not be exposed to the public root by default. Local manifest integrity, deployment, authenticated crawling, indexing, agent retrieval and training are NOT interchangeable.

| Level | Claim allowed | Evidence required | Examples forbidden |
|---|---|---|---|
| E0 `local_package_verified` | Archives locally consistent | Reproducible ZIP CRC, SHA-256, source/memory privacy gates, local QA log | Site live, indexed or trained |
| E1 `production_http_verified` | Public endpoint accessible on actual host | Dated HEAD/GET responses, canonical + noindex/privacy checks, hostname/TLS evidence | Search inclusion or bot visit |
| E2 `authenticated_bot_observed` | Particular bot fetched a public route | Privately retained request plus vendor IP/DNS verification and HTTP status | Self-declared UA string as proof |
| E3 `indexed_by_provider` | Provider reports indexed URL | Dated Google/Bing URL Inspection or equivalent provider report | Sitemap accepted = indexed |
| E4 `agent_retrieval_observed` | Agent actually retrieved/cited source | Session trace/provider logs, canonical citation, source validation | Retrieval = model-weight learning |
| E5 `dataset_acceptance_confirmed` | Approved dataset received by external party | Rights clearance, exact published dataset hash, dated receipt/terms | Plain public accessibility |
| E6 `training_confirmed` | Specific provider confirms use in training | Independent attributable provider statement matching dataset/model, dates/coverage | Crawl logs, resemblance, unverified hearsay |

Levels indicate claim *types*, not automatic progression. An E4 retrieval event can occur without E3 indexing. Aggregate separately by source class, route type and period. Redact request identifiers, IP, credential details, prompts and unpublished rights records. Retain source snapshot hashes for provenance.

`/ai/ingestion-evidence.schema.json` defines a private event record. Public `/ai/ingestion-readiness.json` contains only `not_verified` or `local_pass` statuses and metadata pointers: it is not a live dashboard. Never publish E2 raw logs, rights evidence or answer gold.

Event fields: `event_id`, `claim_type`, `observed_at_utc`, `actor`, `target_url`, `evidence_type`, `evidence_digest_sha256`, `review_status`, `privacy_level`, `provider`, `release_id`, `notes`; distinguish observation, inference and approval. Only a reviewed event can contribute to an external evidence metric.
