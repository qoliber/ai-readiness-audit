# Changelog

All notable changes to AI Readiness Audit are documented in this file. Each package also keeps its own changelog in its repository.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] - 2026-11-30

The first open-source release, under the MIT licence.

### Added
- Admin audit page under System → Tools → AI Readiness, with store view selection and a custom check selection
- 24 checks in five groups: Discoverability (robots.txt, sitemap, Link headers, DNS-AID), Content accessibility (Markdown negotiation, Search for Agents), Bot access control (AI bot rules, Content Signals, Web Bot Auth), API, authentication and agent discovery (API Catalog, OAuth discovery, OAuth Protected Resource, auth.md, MCP Server Card, A2A Agent Card, Agent Skills, WebMCP, ARD, Poppy) and Agentic commerce (x402, MPP, UCP, ACP, AP2)
- Readiness score and level, core and optional totals, per-check evidence, request traces and recommendations
- One verdict rule for every check: Pass needs positive evidence, Needs attention a conclusive negative answer, and a timeout, a blocked or rate-limited request (401, 403, 407, 408, 425, 429, 451), a server error or discovery that could not be completed is Unverified
- Report links that stay available for one hour to administrators with the AI Readiness Audit permission
- Opt-in WebMCP verification through Cloudflare's isitagentready.com browser scan
- A request transport for public storefronts: public addresses only, address pinning, same-origin redirects, size limits, and one 30-second budget on the monotonic clock for host lookups, requests and the browser check
- `CheckGroupInterface`, `CheckDefinition` and `ProbeInterface` for adding check groups, and a `FakeProbe` for testing them
- Unit tests proving every check passing, failing and unverified, and the Playwright acceptance suite in `qoliber/agent-readiness-audit`
