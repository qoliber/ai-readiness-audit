# Agentic commerce

Adds the **Agentic commerce** group to the audit: whether an agent can find out how to pay and check out. All its checks are optional, because each covers a protocol only some stores offer. Its results appear in [Read the report](../usage.md#read-the-report).

## Package

`qoliber/agent-readiness-commerce`, version 1.1.0. Install it with `composer require qoliber/agent-readiness-commerce` ([Installation](../installation.md)).

Requires: `qoliber/agent-readiness-audit`.

## Configuration

This module has no configuration fields. Who can run audits is set by a role permission: see [Configuration](../configuration.md).

## Checks

| Check | Core or optional | What it looks for |
|---|---|---|
| x402 | Optional | An HTTP 402 payment challenge with valid x402 payment requirements on the home page, `/api` or `/api/v1`. A public HTTPS store listed in Coinbase's public x402 catalog without a live challenge gives a warning |
| Machine Payments Protocol (MPP) | Optional | An OpenAPI 3.1 or later document at `/openapi.json` whose operations carry `x-payment-info` offers and a 402 response |
| Universal Commerce Protocol (UCP) | Optional | The store view's UCP profile at `.well-known/ucp`, with versioned service bindings and capability schemas. A profile with no service bindings gives a warning |
| Agentic Commerce Protocol (ACP) | Optional | An ACP manifest at `/.well-known/acp.json` with its protocol versions, API base URL, transports and services |
| Agent Payments Protocol (AP2) | Optional | The AP2 Mandates extension with its checkout capability in the UCP profile, or an AP2 extension with a role in the A2A Agent Card |

## Verified by tests

- Unit tests: 50 tests in 3 classes. `VerdictMatrixTest` proves every check of this module three ways: it passes on a storefront that publishes what it looks for, needs attention on one that conclusively does not or serves an invalid document, and stays unverified when the storefront answers 503, 429 or 403 or times out.
- Playwright: `Test/Playwright/verdicts.json` declares what each check reports on the six test storefronts of the [audit package's suite](https://github.com/qoliber/agent-readiness-audit/tree/main/Test/Playwright), which runs every check through Magento's scanner and asserts each result exactly; the admin report tests confirm each result row.
- Real Magento storefront: the integration suite of [`qoliber/ai-readiness-suite`](https://github.com/qoliber/ai-readiness-suite) audits a Magento storefront running Qoliber's storefront modules ([Agent Readiness](https://github.com/qoliber/agent-readiness) with its Markdown and UCP companions, [Markdown Content](https://github.com/qoliber/markdown-content), [UCP](https://github.com/qoliber/ucp) and [UCP MCP](https://github.com/qoliber/ucp-mcp)), with robots.txt rules set in Magento's own configuration, and asserts that the Universal Commerce Protocol (UCP) check passes with UCP enabled. With all of them enabled the storefront reaches Verified level 4, Agent-Integrated.
