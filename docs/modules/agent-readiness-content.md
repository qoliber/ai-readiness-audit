# Content accessibility

Adds the **Content accessibility** group to the audit: whether an agent can ask for your pages in Markdown and search your catalog. Its results appear in [Read the report](../usage.md#read-the-report).

## Package

`qoliber/agent-readiness-content`, version 1.1.0. Install it with `composer require qoliber/agent-readiness-content` ([Installation](../installation.md)).

Requires: `qoliber/agent-readiness-audit`, `symfony/yaml`.

## Configuration

This module has no configuration fields. Who can run audits is set by a role permission: see [Configuration](../configuration.md).

## Checks

| Check | Core or optional | What it looks for |
|---|---|---|
| Markdown negotiation | Core | `text/markdown` for a request with `Accept: text/markdown`, and a distinct HTML page for `Accept: text/html`, on the store view's home page. A response a shared cache could mix up, without `Vary: Accept` or a private cache policy, gives a warning |
| Search for Agents | Optional | A GET search template advertised in the HTML head (`agent:search` or `agent:endpoint`) and in the Markdown front matter, or at `.well-known/search`, that answers two test queries with different Markdown results. A search that answers but is not advertised the same way in both gives a warning |

## Verified by tests

- Unit tests: 19 tests in 2 classes. `VerdictMatrixTest` proves every check of this module three ways: it passes on a storefront that publishes what it looks for, needs attention on one that conclusively does not or serves an invalid document, and stays unverified when the storefront answers 503, 429 or 403 or times out.
- Playwright: `Test/Playwright/verdicts.json` declares what each check reports on the six test storefronts of the [audit package's suite](https://github.com/qoliber/agent-readiness-audit/tree/main/Test/Playwright), which runs every check through Magento's scanner and asserts each result exactly; the admin report tests confirm each result row.
- Real Magento storefront: the integration suite of [`qoliber/ai-readiness-suite`](https://github.com/qoliber/ai-readiness-suite) audits a Magento storefront running Qoliber's storefront modules ([Agent Readiness](https://github.com/qoliber/agent-readiness) with its Markdown and UCP companions, [Markdown Content](https://github.com/qoliber/markdown-content), [UCP](https://github.com/qoliber/ucp) and [UCP MCP](https://github.com/qoliber/ucp-mcp)), with robots.txt rules set in Magento's own configuration, and asserts that Markdown negotiation (from Markdown Content) and Search for Agents (from Agent Readiness, its Markdown companion and Markdown Content) pass. With all of them enabled the storefront reaches Verified level 4, Agent-Integrated.
