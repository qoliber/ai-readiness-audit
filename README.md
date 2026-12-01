# AI Readiness Audit for Magento 2 and Mage-OS

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE.md)
[![Packagist](https://img.shields.io/packagist/v/qoliber/ai-readiness-audit.svg)](https://packagist.org/packages/qoliber/ai-readiness-audit)
![PHP 8.3 to 8.5](https://img.shields.io/badge/PHP-8.3%20to%208.5-777bb4.svg)
[![Mage-OS runtime verified](https://img.shields.io/badge/Mage--OS-runtime%20verified-f26322.svg)](docs/installation.md#compatibility)

AI assistants, shopping agents and answer engines now visit your store alongside browsers and search crawlers. **AI Readiness Audit** shows you, from your Magento admin, what those agents can find on a store view today, scores it, and tells you what to publish next.

![The report summary: a 100% readiness score, verified level 5 Agent-Native, and the core and optional check totals](docs/images/admin-ai-readiness-report.png)

```bash
composer require qoliber/ai-readiness-audit
bin/magento setup:upgrade
```

Then open **System → Tools → AI Readiness** in Magento Admin. Full steps: [Installation](docs/installation.md).

## What it checks

24 checks in five groups, run against the store view's public storefront the way an outside agent sees it.

| Group | Checks |
|---|---|
| [Discoverability](docs/modules/agent-readiness-discoverability.md) | robots.txt, Sitemap, Link headers, DNS for AI Discovery (DNS-AID) |
| [Content accessibility](docs/modules/agent-readiness-content.md) | Markdown negotiation, Search for Agents |
| [Bot access control](docs/modules/agent-readiness-bot-access.md) | AI bot rules, Content Signals, Web Bot Auth |
| [API, authentication and agent discovery](docs/modules/agent-readiness-capabilities.md) | API Catalog, OAuth / OIDC discovery, OAuth Protected Resource, Auth.md, MCP Server Card, A2A Agent Card, Agent Skills, WebMCP, Agentic Resource Discovery (ARD), Personal Agent Protocol (Poppy) |
| [Agentic commerce](docs/modules/agent-readiness-commerce.md) | x402, Machine Payments Protocol (MPP), Universal Commerce Protocol (UCP), Agentic Commerce Protocol (ACP), Agent Payments Protocol (AP2) |

Every result is one of: **Pass** (positive evidence), **Needs attention** (a conclusive negative answer), **Warning** (available but incomplete), **Unverified** (a timeout, a blocked or rate-limited request, a server error or discovery that could not finish) or **Informational**. Unverified results never lower the score.

## What you get

- **A readiness score and a level.** The score is the share of core checks that passed. The level runs from 0, Not Ready, to 5, Agent-Native, and shows only when the results settle it. See [the readiness level](docs/usage.md#the-readiness-level).
- **A next step for every finding.** A check that needs attention names the file, header or record to publish.
- **The evidence behind each result.** Audit details list every storefront request a check made, with status and timing.
- **A report link** your team can open for an hour, without scanning again.
- **Every store view on its own.** Each active store view is audited at its own storefront address.

![The AI Readiness screen: store view, Customize checks, the optional Cloudflare WebMCP check and Run audit](docs/images/admin-ai-readiness.png)

## Safe on a live store

The audit only sends read requests, from your own server, to the store view's public address. Before any request it refuses addresses that resolve to private, loopback or reserved IP ranges and non-standard ports, pins the connection to the address it checked, follows redirects only within the storefront's origin and caps response sizes. One 30-second budget covers every DNS lookup, request and the optional browser check, so a slow storefront still produces a complete report. There is no account to create and no API key.

Three services outside your store take part, and the screen says so: Cloudflare's public DNS resolver for the DNS-based checks, one page of Coinbase's public x402 catalog (without your store's address), and, only when you tick **Verify WebMCP with Cloudflare** for an audit, Cloudflare's isitagentready.com browser check.

## Packages

`qoliber/ai-readiness-audit` installs all six packages. Each can also be installed on its own: the audit package adds the screen, and each check package adds one group.

| Package | Repository | Adds |
|---|---|---|
| `qoliber/agent-readiness-audit` | [agent-readiness-audit](https://github.com/qoliber/agent-readiness-audit) | The admin screen, scanner, score, reports and the request transport every check uses |
| `qoliber/agent-readiness-discoverability` | [agent-readiness-discoverability](https://github.com/qoliber/agent-readiness-discoverability) | Discoverability checks |
| `qoliber/agent-readiness-content` | [agent-readiness-content](https://github.com/qoliber/agent-readiness-content) | Content accessibility checks |
| `qoliber/agent-readiness-bot-access` | [agent-readiness-bot-access](https://github.com/qoliber/agent-readiness-bot-access) | Bot access control checks |
| `qoliber/agent-readiness-capabilities` | [agent-readiness-capabilities](https://github.com/qoliber/agent-readiness-capabilities) | API, authentication and agent discovery checks |
| `qoliber/agent-readiness-commerce` | [agent-readiness-commerce](https://github.com/qoliber/agent-readiness-commerce) | Agentic commerce checks |

## Make the checks pass

Magento's own robots.txt settings are enough for three checks ([how](docs/usage.md#pass-the-first-checks-with-magentos-robotstxt)). Qoliber's open-source storefront modules publish most of the rest; [`qoliber/ai-readiness-suite`](https://github.com/qoliber/ai-readiness-suite) installs them together with this audit:

| Module | Makes these checks pass |
|---|---|
| [Markdown Content](https://github.com/qoliber/markdown-content) | Markdown negotiation |
| [Agent Readiness](https://github.com/qoliber/agent-readiness) | Link headers, API Catalog, Agent Skills, ARD, and with Markdown Content, Search for Agents |
| [UCP](https://github.com/qoliber/ucp) and [UCP MCP](https://github.com/qoliber/ucp-mcp) | Universal Commerce Protocol and MCP Server Card |

With all of them enabled, a Magento store reaches Verified level 4, Agent-Integrated, which the suite's integration tests check.

## Documentation

| Page | Read it to |
|---|---|
| [Installation](docs/installation.md) | install the packages and check the result |
| [Configuration](docs/configuration.md) | decide who may run audits and which store views can be audited |
| [Usage](docs/usage.md) | run an audit, read the score, the level and each result, share a report |
| [Troubleshooting](docs/troubleshooting.md) | fix a missing menu, unverified checks or an expired report |
| [Developer guide](docs/developer.md) | add your own checks, understand the request policy, run the tests |
| [Modules](docs/modules/README.md) | see what each check looks for, package by package |
| [Changelog](CHANGELOG.md) | see what changed in each release |

The same pages are published as the [project wiki](https://github.com/qoliber/ai-readiness-audit/wiki). [`llms.txt`](llms.txt) lists them for AI assistants, and [`AGENTS.md`](AGENTS.md) tells coding agents how to work on this project.

## Requirements

PHP 8.3, 8.4 or 8.5 with `curl`, `magento/framework` ^103.0, and outbound HTTPS from the server to the storefront. See [Compatibility](docs/installation.md#compatibility) for the tested platform and PHP combinations.

## Tested

Each package proves every one of its checks three ways in unit tests: a pass on a storefront that publishes what it looks for, a conclusive failure on one that does not, and an unverified result when the storefront answers 503, 429 or 403 or times out. 308 unit tests in all. The audit package ships its own Playwright suite (32 tests): admin flows, access control, report links, and the scanner against six test storefronts, including one that turns the audit away and one slower than the audit allows, in developer and production mode. The release gate installs the packaged releases into fresh projects and runs these suites. The work on Mage-OS and Magento Open Source is tracked in the [compatibility table](docs/installation.md#compatibility).

## Contributing and support

Issues and pull requests are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). Report security issues privately as described in [SECURITY.md](SECURITY.md). For commercial support or custom work, contact [Qoliber](https://qoliber.com).

## License

[MIT](LICENSE.md) © Qoliber
