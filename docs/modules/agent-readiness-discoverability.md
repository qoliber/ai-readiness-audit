# Discoverability

Adds the **Discoverability** group to the audit: whether agents can find your pages and discovery documents. Its results appear in [Read the report](../usage.md#read-the-report).

## Package

`qoliber/agent-readiness-discoverability`, version 1.1.0. Install it with `composer require qoliber/agent-readiness-discoverability` ([Installation](../installation.md)).

Requires: `qoliber/agent-readiness-audit`.

## Configuration

This module has no configuration fields. Who can run audits is set by a role permission: see [Configuration](../configuration.md).

## Checks

| Check | Core or optional | What it looks for |
|---|---|---|
| robots.txt | Core | A UTF-8 `/robots.txt` with at least one valid `User-agent` line, served as `text/plain` |
| Sitemap | Core | An XML sitemap or sitemap index, plain or gzip, with an HTTP or HTTPS location. It passes when robots.txt declares it, and gives a warning when only `/sitemap.xml` exists. Large sitemaps are read from a 256 KB sample |
| Link headers | Core | A `Link` header on the storefront with a discovery relation such as `api-catalog`, `service-desc`, `service-doc`, `describedby` or `sitemap` |
| DNS for AI Discovery (DNS-AID) | Core | A DNSSEC-signed SVCB or HTTPS record for `_index`, `_a2a` or `_mcp` under `_agents.` plus the store's host, naming an agent endpoint, that is not a wildcard answer. Looked up through Cloudflare's public DNS resolver |

## Verified by tests

- Unit tests: 40 tests in 3 classes. `VerdictMatrixTest` proves every check of this module three ways: it passes on a storefront that publishes what it looks for, needs attention on one that conclusively does not or serves an invalid document, and stays unverified when the storefront answers 503, 429 or 403 or times out.
- Playwright: `Test/Playwright/verdicts.json` declares what each check reports on the six test storefronts of the [audit package's suite](https://github.com/qoliber/agent-readiness-audit/tree/main/Test/Playwright), which runs every check through Magento's scanner and asserts each result exactly; the admin report tests confirm each result row. DNS for AI Discovery needs public DNS, which the test storefronts lack, so there it is expected to be Unverified; the unit tests prove its pass and fail.
- Real Magento storefront: the integration suite of [`qoliber/ai-readiness-suite`](https://github.com/qoliber/ai-readiness-suite) audits a Magento storefront running Qoliber's storefront modules ([Agent Readiness](https://github.com/qoliber/agent-readiness) with its Markdown and UCP companions, [Markdown Content](https://github.com/qoliber/markdown-content), [UCP](https://github.com/qoliber/ucp) and [UCP MCP](https://github.com/qoliber/ucp-mcp)), with robots.txt rules set in Magento's own configuration, and asserts that robots.txt (from Magento's robots.txt) and Link headers (from Agent Readiness) pass. With all of them enabled the storefront reaches Verified level 4, Agent-Integrated.
