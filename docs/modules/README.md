# Modules

AI Readiness Audit is six Magento modules, each its own Composer package and GitHub repository. `qoliber/agent-readiness-audit` adds the audit screen; each of the other five adds one group of checks and is optional. `qoliber/ai-readiness-audit` installs all six.

| Module | Package | What it does |
|---|---|---|
| [AI Readiness Audit](agent-readiness-audit.md) | `qoliber/agent-readiness-audit` | The admin screen, scanner, readiness score and report storage that every check package plugs into |
| [Bot access control](agent-readiness-bot-access.md) | `qoliber/agent-readiness-bot-access` | AI bot rules, Content Signals and Web Bot Auth checks for the AI Readiness Audit |
| [API, authentication and agent discovery](agent-readiness-capabilities.md) | `qoliber/agent-readiness-capabilities` | API Catalog, OAuth, auth.md, MCP, A2A, Agent Skills, WebMCP, ARD and Poppy checks for the AI Readiness Audit |
| [Agentic commerce](agent-readiness-commerce.md) | `qoliber/agent-readiness-commerce` | x402, MPP, UCP, ACP and AP2 checks for the AI Readiness Audit |
| [Content accessibility](agent-readiness-content.md) | `qoliber/agent-readiness-content` | Markdown negotiation and Search for Agents checks for the AI Readiness Audit |
| [Discoverability](agent-readiness-discoverability.md) | `qoliber/agent-readiness-discoverability` | robots.txt, Sitemap, Link headers and DNS for AI Discovery checks for the AI Readiness Audit |
