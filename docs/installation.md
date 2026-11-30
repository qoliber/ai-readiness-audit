# Installation

## Requirements

| Requirement | Version |
|---|---|
| PHP | 8.3, 8.4 or 8.5, with the `curl` extension |
| Magento | Magento Open Source 2.4.7 or later, or Mage-OS (`magento/framework` ^103.0) |
| Magento modules | `Magento_Backend`, `Magento_Store` |
| Outbound connections | Your server must reach the store's public storefront over HTTPS. The audit connects directly and does not use a proxy. |

The check packages also need the PHP extensions `dom`, `libxml`, `xmlreader` and `zlib`, which a standard Magento installation already has.

All packages are on [Packagist](https://packagist.org/packages/qoliber/ai-readiness-audit), so no extra Composer repository or credentials are needed.

## Install everything

`qoliber/ai-readiness-audit` installs the audit and all five check packages, for the full 24-check audit:

```bash
composer require qoliber/ai-readiness-audit
bin/magento setup:upgrade
bin/magento setup:di:compile
bin/magento cache:flush
```

`setup:upgrade` enables the new modules. In production mode, also deploy the admin static content so the audit's stylesheet is published:

```bash
bin/magento setup:static-content:deploy -a adminhtml
```

To install the storefront modules that make most checks pass as well, require [`qoliber/ai-readiness-suite`](https://github.com/qoliber/ai-readiness-suite) instead.

## Install only some check groups

The audit package adds the AI Readiness screen; on its own it has no checks to run. Each check package adds one group of checks.

```bash
composer require qoliber/agent-readiness-audit
```

| Group | Package | Module |
|---|---|---|
| Discoverability: robots.txt, sitemap, Link headers and DNS for AI Discovery | `qoliber/agent-readiness-discoverability` | `Qoliber_AgentReadinessDiscoverability` |
| Content accessibility: Markdown negotiation and Search for Agents | `qoliber/agent-readiness-content` | `Qoliber_AgentReadinessContent` |
| Bot access control: AI bot rules, Content Signals and Web Bot Auth | `qoliber/agent-readiness-bot-access` | `Qoliber_AgentReadinessBotAccess` |
| API, authentication and agent discovery: API Catalog, OAuth, auth.md, MCP Server Card, A2A Agent Card, Agent Skills, WebMCP, ARD and Poppy | `qoliber/agent-readiness-capabilities` | `Qoliber_AgentReadinessCapabilities` |
| Agentic commerce: x402, MPP, UCP, ACP and AP2 | `qoliber/agent-readiness-commerce` | `Qoliber_AgentReadinessCommerce` |

```bash
composer require qoliber/agent-readiness-discoverability qoliber/agent-readiness-bot-access
bin/magento setup:upgrade
bin/magento setup:di:compile
bin/magento cache:flush
```

A check group can also stay installed but switched off: `bin/magento module:disable Qoliber_AgentReadinessCommerce`.

## Verify the installation

1. Sign in to Magento Admin as an administrator whose role includes **AI Readiness Audit** (see [Configuration](configuration.md)).
2. Go to **System → Tools → AI Readiness**.
3. The screen lists your active store views and, under **Customize checks**, one group for each check package you installed.

## Upgrade

```bash
composer update 'qoliber/agent-readiness-*' qoliber/ai-readiness-audit --with-dependencies
bin/magento setup:upgrade
bin/magento setup:di:compile
bin/magento cache:flush
```

Read the [changelog](../CHANGELOG.md) first. Version 1.1 changes the check provider API; providers written for 1.0 keep working (see [Developer guide](developer.md#add-your-own-checks)).

## Uninstall

```bash
bin/magento module:disable Qoliber_AgentReadinessAudit Qoliber_AgentReadinessDiscoverability Qoliber_AgentReadinessContent \
    Qoliber_AgentReadinessBotAccess Qoliber_AgentReadinessCapabilities Qoliber_AgentReadinessCommerce
composer remove qoliber/ai-readiness-audit
bin/magento setup:upgrade
```

The audit keeps no database tables. Saved reports live in Magento's cache and expire within an hour.
