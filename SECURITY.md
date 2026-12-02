# Security and publication boundaries

The repository is public. Never commit credentials, private drafts, account records or private connection data. A private file is still public once it enters a public Git history, even when Pages excludes it.

`content.json` may contain published entries only. Keep drafts in a separate private workspace. Generators ignore entries unless status is `published` and placeholder is false. The security check also rejects unpublished entries in this public repository.

The public GitHub Pages build uses `_config.yml` to exclude authoring JSON, source scripts and documentation. Do not restore a root `.nojekyll`, which would bypass these exclusions. Public articles, artwork, search data and the intended contact address remain public.

Generated pages have an inline CSP with exact SHA-256 script hashes, no inline event handlers or eval permission, no object, form, base, frame or worker sources, and a no-referrer policy. Inline CSS is intentionally allowed for existing layout and dynamic styles. Every build regenerates hashes from the exact delivered scripts.

Checks: `python scripts/check_site_security.py .`. GitHub Actions runs this check with read-only repository permissions and a pinned checkout action. This check is not a complete secret scanner or penetration test and does not replace branch protection.

## Hosting and account items that remain outside page code

GitHub Pages does not expose arbitrary response-header configuration. Full protection from other sites embedding a page requires `Content-Security-Policy: frame-ancestors 'none'` or `X-Frame-Options` from a header-capable host or proxy. Putting these in HTML meta would not enforce protection. `frame-src 'none'` only prevents this page embedding other frames; it does not prevent other pages embedding this site.

Account 2FA, session review and access-token review require the account owner's GitHub security settings. The current connection does not return the 2FA setting, and its integration permission cannot read or change classic branch-protection settings. Review these at https://github.com/settings/security and https://github.com/settings/tokens . Do not share recovery codes, passwords or tokens in chat.

## Header-capable version

The dependency-free Worker implementation in worker/runtime.mjs sends frame-ancestors 'none', X-Frame-Options: DENY, nosniff, no-referrer and Permissions-Policy response headers on successful and error responses. The build bundles public runtime files only. Any legacy-artwork fallback uses a fixed original origin and a fixed path allowlist, strips authentication and cookies, and refuses redirects. No authoring JSON is bundled.

The Worker and GitHub Pages are separate hosting surfaces. Adding Worker headers does not make GitHub Pages start sending arbitrary headers; deployment and public-entry migration must be verified separately.


## Automated traffic

The private Sites Worker can slow sustained requests from a Cloudflare-provided client address. A single Worker instance returns HTTP 429 with Retry-After above 90 page/data requests, 24 unknown or rejected routes, or 240 total requests from that client within a minute. It uses bounded in-memory counters, does not persist addresses, and does not trust X-Forwarded-For. The limits apply per Worker instance. Network-wide and distributed abuse controls require an edge policy at the site’s public front door.

The public GitHub Pages address serves static files and cannot run this Worker or accept custom bot rules. The existing public publication exclusions and browser policies continue to apply. A site-level edge policy for public traffic needs an address and reverse proxy or host that the site owner can configure.

The public robots.txt requests that all crawlers refrain from fetching pages. HTML requests no indexing or archiving. Search hints contain hashed character sequences. The browser checks candidate article pages for exact matches. These measures do not prevent a client from reading public articles or Git history.
