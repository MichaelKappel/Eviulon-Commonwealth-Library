# Production crawler and host-access verification

**Status:** local release checklist only; live LiteSpeed/CDN/WAF checks are NOT performed or passed by the ZIP build. `robots.txt` wildcard `Allow: /` invites polite discovery of public routes while `Disallow` protects `/data/`, `/src/`, `/tests/`, `/private/`, `/admin/`. Root `.htaccess` must deny direct `/tools/` access too; `robots.txt` itself is not a security control and does not provide legal permission.

## Verification sequence (owner/operator after deployment)

1. Verify `https://library.eviulon.com/` is the deployed release via `VERSION.json` and `ai/ingestion-readiness.json`; check DNS/HTTPS certificate/canonical redirects, 200 for public HTML/JSON/XML, readable no-JS HTML, cache headers, 304 conditional, HEAD, content type and sitemap links.
2. Run `python3 tools/ingestion_endpoint_audit.py --base-url https://library.eviulon.com --out <private-local-path>`. Its simulated crawler user-agent header is **not** authentication; report any redirects/challenges, 401, 403, 404, 429, 5xx, noindex or unavailable endpoints.
3. Verify 403/404 for `/data/books.json`, `/data/research/reports.json`, `/src/bootstrap.php`, `/tools/ingestion_endpoint_audit.py`, and `/.uai/public-metadata.uai` (the package must not contain this file at all). Log violations privately and roll back if exposed.
4. From the host firewall/CDN/WAF and LiteSpeed logs **outside public web root**, inspect actual requests for Googlebot, OAI-SearchBot, GPTBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, CCBot, and Bingbot. User-agent labels are forgeable; validate each operator's documented DNS/IP ownership and optionally signed-bot mechanisms; keep IPs/credentials private.
5. Compare robots policy per crawler (e.g. via `urllib.robotparser`), but do not infer indexing or training permissions from Allow. Diagnose each path's HTTP status, redirect count, TLS, canonical URL, `X-Robots-Tag`, HTML `<meta name=robots>`, caching and rate limits.
6. Re-run a small sample during typical bot traffic. Avoid whitelisting all self-declared bot strings, disabling WAF protection, revealing private folders, circumventing external service controls, or claiming successful indexing on the basis of a successful GET.

## Distinct stages

- `local_pass` verifies only files and local HTTP simulation.
- `production_http_verified` requires timestamped externally fetched response/header evidence from the actual host.
- `bot_authenticated` requires vendor IP/DNS validation **plus** a logged request with a public URL/status; human `curl -A GPTBot` cannot satisfy it.
- `index_confirmed` requires independent Search Console/Bing URL inspection or another attributable provider report.
- `retrieval_observed` requires recorded model/provider retrieval traces and verified citation behavior.
- `training_confirmed` requires explicit trusted third-party/provider acknowledgment for the actual dataset, not bot logs or token similarity guesses.

## Privacy and retention

Collect only aggregated telemetry unless incident triage calls for short-lived restricted access logs. Never publish raw IPs, secrets, private project files, model prompts or author rights correspondence. Enable monitoring only after owner consent and configuration. Report samples and failures with timestamps and route fingerprints, not copied manuscripts.
