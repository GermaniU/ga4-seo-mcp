# Changelog

All notable changes to this project are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.1.3] — 2026-12-01

### Changed
- Docs: both READMEs now also present the project as an SEO MCP server (Search Console, Core Web Vitals via PageSpeed Insights and keyword research next to GA4), add a "What you can ask (SEO & analytics)" section that maps real questions to existing tools, extend the tags, and show the Glama score badge. The Spanish README gains a tags line to match.
- `server.json` description now mentions SEO and keyword research (still within the registry's 100-character limit). No version or package changes. No code changes.
- Upgrade the MCP SDK from `mcp[cli]==1.30.0` to `mcp[cli]==2.3.0` (supersedes the Dependabot bump, which left `uv.lock` stale and imported the removed `mcp.server.fastmcp`). `FastMCP` is now `MCPServer`, transport security is passed to `sse_app()` / `streamable_http_app()`, and `serverInfo.version` is set through the constructor instead of a private attribute.
- Tool failures keep reaching the model with their original text (`--enable-writes` hints, PageSpeed/DataForSEO/Google API errors): mcp 2.x would otherwise reduce them to `Error executing tool <name>`.
- The tool set is unchanged: 24 tools by default, 37 with `--enable-writes`.
- Dependabot now tracks Python dependencies with the `uv` ecosystem, so its PRs update `uv.lock` too.

## [0.1.2] — 2026-10-23

### Security
- Pin `mcp[cli]==1.30.0`, the first patched 1.x release for CVE-2026-59951 / GHSA-84m7-p3x7-pcfv, to bound and reclaim StreamableHTTP sessions.
- Stop trusting the distrusted eMudhra root (`emSign ECC Root CA - G3`) in Python HTTPS/gRPC bundles and project build/publish tooling:
  - `certifi>=2026.10.19` is now a direct dependency, and `uv.lock` pins certifi 2026.10.19
    (it excludes that root and restores the other eMudhra roots that 2026.10.18 dropped).
  - `uv>=0.13.4` is required (`[tool.uv] required-version`); CI's `setup-uv` picks it up.
  - The Docker image copies uv 0.13.4 pinned by digest and replaces the base image's pip 25.x
    with a hash-pinned pip 26.2.2 installed by uv.
  - The CI wheel-install check no longer uses the runner's bundled pip: uv installs the same
    hash-pinned pip 26.2.2 into the clean venv first.
  - `grpcio>=1.84.1` and `grpcio-status>=1.84.1` fix gRPC's bundled roots (still contained G3).
  - `pypa/gh-action-pypi-publish@v1.14.3` replaces the vulnerable v1.14.2.
  - Docker release builds use `pull: true` and `no-cache: true`.

## [0.1.1] — 2026-10-19

### Fixed
- Both READMEs now use absolute repository URLs for every link and image. PyPI renders the project description outside the repository, so relative paths (`docs/assets/demo.gif`, `LICENSE`, `docs/TOOLS.md`…) resolved against `pypi.org` and returned 404 — the demo GIF showed as a broken image. Images load from `raw.githubusercontent.com`; prose links point to `blob/main`, which works on GitHub too. No code changes.

## [0.1.0] — 2026-10-19

First public version, derived from an internal prototype with a clean history.

### Security
- **Read-only by default.** Tools that create, update, delete, submit or verify are only registered with `--enable-writes` / `GA4SEO_ENABLE_WRITES=1`.
- MCP annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`) on every tool.
- Minimum OAuth scopes per toolset; every Google client requests only the scope of its call.
- HTTP transport: `127.0.0.1` by default, DNS-rebinding protection on, CORS off unless `MCP_CORS_ORIGINS`, optional `MCP_AUTH_TOKEN` bearer check (401), warning when listening on all interfaces without a token.
- The PageSpeed API key can no longer leak through HTTP error messages; the Google Ads developer token file must be `chmod 600`.

### Added
- Toolsets: `--toolsets` / `GA4SEO_TOOLSETS` (`admin,data,gsc,psi,dataforseo,ads`, default `admin,data,gsc,psi`).
- `bootstrap_site_measurement`: read-only plan of a site's GA4 + Search Console setup, and an idempotent `apply=True` mode behind `--enable-writes` that returns the measurement ID and the DNS TXT token.
- `launch_site_measurement` prompt: plan → confirmation → apply → DNS verification → sitemap → PageSpeed baseline.
- CLI: `ga4-seo-mcp auth-command` (prints the `gcloud` login with the minimum scopes) and `ga4-seo-mcp doctor` (read-only checks of credentials, token scopes and API access), `--version`.
- Service accounts via `GOOGLE_APPLICATION_CREDENTIALS`.
- Docker image (non-root, stdio entrypoint), `server.json` for the MCP Registry (PyPI + OCI), CI (ruff, pytest on 3.11/3.12, wheel install, stdio and Docker smoke tests, gitleaks) and a tag-triggered release workflow.
- `docs/TOOLS.md` generated from the live registry, `docs/AUTH.md`, `docs/ARCHITECTURE.md`, `README.es.md`.
- GA4 Admin API tools (accounts, properties, data streams, key events, custom dimensions, Google Ads links).
- GA4 Data API tools (flexible reports, realtime, top pages, events, traffic sources, conversions, portfolio audit).
- Search Console tools (top queries, page performance, sitemaps, domain verification over DNS TXT).
- PageSpeed Insights tools (Lighthouse lab data and CrUX field data).
- Optional keyword research toolsets: DataForSEO and Google Ads Keyword Planner (`[ads]` extra).

### Changed (from the internal prototype)
- Tool descriptions and prompts rewritten in English; prompts reference the real tool names.
- `create_property` requires `time_zone` and `currency_code` instead of defaulting to Mexico/MXN.
- PageSpeed requests encode the audited URL properly (URLs with query strings used to break).
- The HTTP default port is `8000`.

[Unreleased]: https://github.com/GermaniU/ga4-seo-mcp/compare/v0.1.3...HEAD
[0.1.3]: https://github.com/GermaniU/ga4-seo-mcp/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/GermaniU/ga4-seo-mcp/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/GermaniU/ga4-seo-mcp/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/GermaniU/ga4-seo-mcp/releases/tag/v0.1.0
