# AI Readiness Audit

Adds the AI Readiness screen to Magento Admin and runs the checks that the check packages register. It lists the active store views, runs every installed check or a custom selection against the selected store view's public storefront, works out the readiness score and level, and keeps each report for one hour behind a report link. It also owns the probe transport the checks use: requests stay on the store view's public origin, follow same-origin redirects only, and share a 30-second budget. See [Run an audit](../usage.md#run-an-audit) and [Read the report](../usage.md#read-the-report).

## Package

`qoliber/agent-readiness-audit`, version 1.0.0. Install it with `composer require qoliber/agent-readiness-audit` ([Installation](../installation.md)).

Requires: `magento/framework`, `magento/module-backend`, `magento/module-store`.

## Configuration

This module has no configuration fields. Who can run audits is set by a role permission: see [Configuration](../configuration.md).

## Admin interface

- System → Tools → AI Readiness: the audit screen and its reports.
- Permission: **AI Readiness Audit** (`Qoliber_AgentReadinessAudit::scan`) under System → Tools.

## Verified by tests

- Unit tests: 71 tests in 11 classes. They cover the scanner and the provider contract, the readiness score, report storage, the request policy, the shared Link header parser, and the time budget: a name server that never answers, a response that never comes and a browser check that stalls all end within the budget.
- Playwright: the package's own suite (`Test/Playwright`, 32 tests) covers the audit form and stylesheet, a full audit with score, level and totals, Customize checks, Audit details, the report link, results that need attention or warn, the validation and expired-report messages, a report too large to save, and access for signed-out visitors and administrators without the permission, including scan requests without the permission or the admin form key. It runs the scanner against six test storefronts, among them one that turns the audit away with 503, 429 and 403 and one slower than the audit allows, which must still end within 30 seconds with a complete report.
- Production mode: the suite runs against compiled code and deployed static files, the stylesheet compiles with the LESS compiler `setup:static-content:deploy` uses for both admin themes, and an audit of a storefront that is not public is refused before a single request is sent.
- Real Magento storefront: the integration suite of [`qoliber/ai-readiness-suite`](https://github.com/qoliber/ai-readiness-suite) audits a Magento storefront running Qoliber's storefront modules ([Agent Readiness](https://github.com/qoliber/agent-readiness) with its Markdown and UCP companions, [Markdown Content](https://github.com/qoliber/markdown-content), [UCP](https://github.com/qoliber/ucp) and [UCP MCP](https://github.com/qoliber/ucp-mcp)), with robots.txt rules set in Magento's own configuration, and asserts every check those modules implement and the readiness level, Verified level 4, Agent-Integrated.
