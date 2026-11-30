# Changelog

All notable changes to AI Readiness Audit are documented in this file. Each package also keeps its own changelog in its repository.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] - 2026-11-30 — `qoliber/ai-readiness-audit`

The first release of the metapackage, installing the six audit packages at 1.1. All packages are open source under the MIT licence from this release.

### Audit packages 1.1.0

#### Added
- One verdict rule for every check: Pass needs positive evidence, Needs attention a conclusive negative answer, and a timeout, a blocked or rate-limited request (401, 403, 407, 408, 425, 429, 451), a server error or discovery that could not be completed is Unverified
- `CheckGroupInterface` and `CheckDefinition`: a check group declares each check's ID, label and scoring and its heading, so a new group registers, appears in Customize checks and the report, and reports an error under its own label without changes to the scanner
- `ProbeInterface` and a `FakeProbe` for testing checks without the network; every check package proves each of its checks passing, failing and unverified
- A shared RFC 8288 `Link` header parser that accepts extended parameters such as `title*`
- The Playwright acceptance suite ships in the audit package, and each check package declares its expected results in `Test/Playwright/verdicts.json`

#### Changed
- Host name lookups, every storefront and DNS-over-HTTPS request and the Cloudflare browser check share one 30-second budget on the monotonic clock; a slow resolver, storefront or browser scan still ends with a complete report
- DNS for AI Discovery needs every query answered before it reports a missing record
- ARD and MCP Server Card are unverified, not failed, when a discovery source could not be read; OAuth, Auth.md and Poppy likewise when the metadata they depend on could not be read
- x402 stays unverified when Coinbase's Bazaar catalog could not be read
- Released under the MIT licence

#### Deprecated
- `CheckProviderInterface`: its checks still run, labelled from their IDs and counted as core checks

## [1.0.0] - 2026-11-27 — audit packages

### Added
- Admin audit page under System → Tools → AI Readiness with store view selection and a custom check selection
- Readiness score and level, core and optional totals, per-check evidence, request traces and recommendations
- Report links that stay available for one hour to administrators with the AI Readiness Audit permission
- Opt-in WebMCP verification through Cloudflare's isitagentready.com browser scan
- Public-origin probe transport with address pinning, same-origin redirects, size limits and a shared time budget
- Discoverability: robots.txt, sitemap, Link header and DNS-AID checks
- Content accessibility: Markdown negotiation and Search for Agents checks
- Bot access control: AI bot rules, Content Signals and Web Bot Auth checks
- API, authentication and agent discovery: API Catalog, OAuth discovery, OAuth Protected Resource, auth.md, MCP Server Card, A2A Agent Card, Agent Skills, WebMCP, ARD and Poppy checks
- Agentic commerce: x402, MPP, UCP, ACP and AP2 checks
