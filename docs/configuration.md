# Configuration

AI Readiness Audit has no settings under Stores → Configuration. You decide who can run audits, and the store views you already have decide what is audited. The options for a single audit, such as which checks to run, are on the audit screen itself (see [Usage](usage.md#run-an-audit)).

## Who can run audits

Access is controlled by one permission, **AI Readiness Audit** (`Qoliber_AgentReadinessAudit::scan`), under **System → Tools** in the role resources.

1. Go to **System → Permissions → User Roles** and open the role.
2. Open **Role Resources** and select **AI Readiness Audit** under System → Tools.
3. Save the role.

The permission covers the AI Readiness screen, running an audit and opening a saved report. An administrator without it does not see the menu entry and is denied a report link someone shares with them.

## Which store views can be audited

The store view list on the audit screen shows every active store view whose storefront address is a valid HTTP or HTTPS URL without a query string. The audit uses the store view's secure base URL when its storefront runs on HTTPS, and its unsecure base URL otherwise.

To audit a store view:

- set it to **Enabled** under Stores → All Stores;
- give it a public storefront address in **Stores → Configuration → General → Web → Base URLs** (and **Base URLs (Secure)**) at the store view scope, or inherit one from the website.

The address must resolve to a public IP address on the standard port: 443 for HTTPS, 80 for HTTP. Redirects are followed only within the same scheme, host and port, so set the base URL to the address your storefront answers on, not one that redirects elsewhere.

## Settings by check package

The check packages have no configuration of their own. Each module page describes its checks:

| Package | Module page |
|---|---|
| `qoliber/agent-readiness-audit` | [AI Readiness Audit](modules/agent-readiness-audit.md) |
| `qoliber/agent-readiness-discoverability` | [Discoverability](modules/agent-readiness-discoverability.md) |
| `qoliber/agent-readiness-content` | [Content accessibility](modules/agent-readiness-content.md) |
| `qoliber/agent-readiness-bot-access` | [Bot access control](modules/agent-readiness-bot-access.md) |
| `qoliber/agent-readiness-capabilities` | [API, authentication and agent discovery](modules/agent-readiness-capabilities.md) |
| `qoliber/agent-readiness-commerce` | [Agentic commerce](modules/agent-readiness-commerce.md) |
