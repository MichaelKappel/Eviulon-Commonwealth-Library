# Website hotfix HF1 — December 13, 2026

The 3.16.1 content release is unchanged. This website-only build restores a visible version and release history; it corrects the stale internal changelog and release-manifest download counts. Footer version comes from VERSION.json. The public /changelog/ and /release-status.json endpoints and homepage request no-store; existing canonical reading-cache behavior remains unchanged. The public Atom feed continues to describe book updates, not website build history.

Deploy the contents of the corrected root ZIP, including .htaccess, directly to the actual library.eviulon.com document root. Replace existing files. Back up the previous root first. Purge host/LiteSpeed/CDN and browser caches; an existing cache can serve stale pages despite new headers. Inspect /release-status.json for build HF1, then verify homepage, Book XI (246 pages), Book XVI (124 pages), downloads and footer. If status is absent or stale, confirm the subdomain document root, archive extraction level and active PHP/rewrite configuration. No corpus update or Hugging Face upload is required for HF1.

Local QA: 3,743 HTML snapshots hash-checked; 40 dynamic parity samples; 21 topic pages checked against PHP rendering; 3,770 sitemap URLs; 7,638 existing static-delivery records; 5,213 unchanged source content fingerprints. Local PHP HTTP checks confirmed homepage, cache-busted homepage, history, status, history JSON, both books, topics and downloads; direct internal source/cache and raw changelog requests returned 403. Public /changelog/ is linked from the footer; it is not added to the legacy sitemap inventory in this targeted hotfix. Production Apache/LiteSpeed and cache purge are not verified; the owner reports deploying 3.16.1, but the retrieved public homepage snapshot showed the older 3.15.27 edition. No claim of confirmed origin deployment or live HF1.

---

# Maintenance revision QA2 — v2026.11.26.3.15.27 edition set

PASS: all 15 local website release stages passed in one uninterrupted final QA2 run. Book XIII lineage graphic restored across print, EPUB, Markdown and canonical page; all manuscripts and pagination unchanged. Expanded local EPUB structural checks pass. External deployment, official EPUBCheck, retailer approval, rights, print proofs and training remain unverified.
