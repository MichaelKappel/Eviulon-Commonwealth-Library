# Search Console and Bing Webmaster Tools: owner-verification runbook

This document contains **instructions only**. No ownership challenge, sitemap submission, IndexNow registration, crawling, indexing or rankings were performed by this release.

## Google Search Console

1. Sign into the official Google Search Console as the authorized site owner. Add the `eviulon.com` domain property if DNS access is available, or a URL-prefix property for `https://library.eviulon.com/`.
2. Use the issued DNS TXT challenge or other approved verification method, carefully preserving existing DNS. Do not put credentials/tokens in this public repository or a ChatGPT response. Verify ownership and record only an evidence reference in the private dashboard.
3. In Sitemaps, submit `https://library.eviulon.com/sitemap.xml`. The index has 17 child sitemaps, with 3,729 canonical site URLs in the current source-grounded release (not a promise of Google indexing). Note discovered versus indexed URLs and actual errors.
4. Use URL Inspection on samples: home, `/for-agents/`, a current official book landing/print page, a topic page, `/research/` and one clearly supplemental report. Check selected canonical, crawl/index permissions, 200 response, rendered and raw HTML; compare with release metadata.
5. Review indexing exclusions, duplicate canonicals, server errors, robots rules and any manual actions. Check again after Google reprocesses. A submitted sitemap does not guarantee indexing or ranking.

## Bing Webmaster Tools

1. Add/verify the site in Bing Webmaster Tools, optionally importing verified Search Console ownership where supported, or applying Bing's current DNS/file/meta verification method.
2. Submit the **same** `https://library.eviulon.com/sitemap.xml` under Sitemaps; check discovery, crawled and excluded URLs and crawl errors.
3. Optionally configure IndexNow **only with owner approval** and a private per-site verification key. The existing codebase defaults IndexNow offline/opt-in. Do not include the key in the archives or invent submitted notifications.
4. Inspect sampled URLs and compare with Google findings. Distinguish accepted submission from discovered, crawled and indexed states.

## Private evidence template

Collect service, property identifier (redacted), verification method, verified timestamp, sitemap submission receipt/ID, inspection URL, result/canonical, collected timestamp, screenshot or export hash, access role and remediation. Enter into private metrics ledger using `ai/ingestion-evidence.schema.json`, with `index_confirmed` only on actual attributable evidence. Do not expose the private evidence export publicly.

References: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap ; https://developers.google.com/search/docs/monitor-debug/search-console-start ; https://www.bing.com/webmasters/help/add-and-verify-site-12184f8b ; https://www.bing.com/webmasters/help/sitemaps-3b5cf6ed ; https://www.bing.com/webmasters/help/indexnow-0z209wby
