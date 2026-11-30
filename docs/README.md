# AI Readiness Audit documentation

AI Readiness Audit adds **System → Tools → AI Readiness** to Magento Admin: pick a store view, run up to 24 checks on its public storefront, and read a readiness score, a readiness level and a next step for every finding.

## Start here

1. [Installation](installation.md): `composer require qoliber/ai-readiness-audit`, then `bin/magento setup:upgrade`.
2. [Configuration](configuration.md): give your admin role the **AI Readiness Audit** permission and check each store view's storefront address.
3. [Usage](usage.md): run an audit, read the score, the level and each result, and share the report.

## Reference

| Page | Covers |
|---|---|
| [Usage](usage.md) | The audit screen, Customize checks, the Cloudflare WebMCP option, the score, the six readiness levels, result statuses, Audit details and report links |
| [Troubleshooting](troubleshooting.md) | Every message the audit shows, what causes it and how to fix it |
| [Developer guide](developer.md) | Architecture, admin routes, ACL, the request policy, the verdict rule, adding your own checks, and the tests |
| [Modules](modules/README.md) | What each check looks for, package by package |
| [Changelog](../CHANGELOG.md) | Changes in each release |

## Check reference

| Group | Package | Checks |
|---|---|---|
| [Discoverability](modules/agent-readiness-discoverability.md) | `qoliber/agent-readiness-discoverability` | robots.txt, Sitemap, Link headers, DNS for AI Discovery |
| [Content accessibility](modules/agent-readiness-content.md) | `qoliber/agent-readiness-content` | Markdown negotiation, Search for Agents |
| [Bot access control](modules/agent-readiness-bot-access.md) | `qoliber/agent-readiness-bot-access` | AI bot rules, Content Signals, Web Bot Auth |
| [API, authentication and agent discovery](modules/agent-readiness-capabilities.md) | `qoliber/agent-readiness-capabilities` | API Catalog, OAuth / OIDC discovery, OAuth Protected Resource, Auth.md, MCP Server Card, A2A Agent Card, Agent Skills, WebMCP, ARD, Poppy |
| [Agentic commerce](modules/agent-readiness-commerce.md) | `qoliber/agent-readiness-commerce` | x402, MPP, UCP, ACP, AP2 |

These pages are also the [project wiki](https://github.com/qoliber/ai-readiness-audit/wiki), which is rebuilt from this folder on every change to `main`.
