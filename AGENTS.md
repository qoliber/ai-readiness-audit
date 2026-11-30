# AGENTS.md

Guidance for AI coding agents and assistants working on this repository.

## What this repository is

`qoliber/ai-readiness-audit` is a Composer **metapackage** plus the documentation of AI Readiness Audit, a Magento 2 / Mage-OS extension. It contains no PHP. The code lives in six package repositories:

| Package | Repository | Contains |
|---|---|---|
| `qoliber/agent-readiness-audit` | github.com/qoliber/agent-readiness-audit | Admin screen, `Scanner`, `ReadinessScore`, `ReportStore`, request transport (`HttpClient`, `Resolver`, `ProbeSession`, `TimeBudget`), the API (`Api/`), and the Playwright suite (`Test/Playwright`) |
| `qoliber/agent-readiness-discoverability` | github.com/qoliber/agent-readiness-discoverability | robots.txt, Sitemap, Link headers, DNS-AID checks |
| `qoliber/agent-readiness-content` | github.com/qoliber/agent-readiness-content | Markdown negotiation, Search for Agents |
| `qoliber/agent-readiness-bot-access` | github.com/qoliber/agent-readiness-bot-access | AI bot rules, Content Signals, Web Bot Auth |
| `qoliber/agent-readiness-capabilities` | github.com/qoliber/agent-readiness-capabilities | API Catalog, OAuth, Auth.md, MCP Server Card, A2A, Agent Skills, WebMCP, ARD, Poppy |
| `qoliber/agent-readiness-commerce` | github.com/qoliber/agent-readiness-commerce | x402, MPP, UCP, ACP, AP2 |

## Layout

- `README.md`: the project's front page.
- `docs/`: the user and developer documentation. It is the source of the GitHub wiki: `.github/workflows/wiki.yml` rebuilds the wiki from it on every push to `main`. Edit `docs/`, never the wiki.
- `docs/images/`: screenshots of the admin screen, referenced from the pages.
- `llms.txt`: an index of the docs for language models. Keep it in step with `docs/`.
- `CHANGELOG.md`: the product changelog across the six packages.
- `dev/ci/`: the release gate, which builds versioned package artifacts and installs them into a fresh Magento or Mage-OS project.

## Rules for changes

- Documentation describes behaviour the code and its tests show. Check a claim against the package source before writing it.
- Relative links only between pages in `docs/`; images as `images/<name>.png`. Absolute links for other repositories.
- A change to behaviour needs an entry in the affected package's `CHANGELOG.md` and here, in [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format.
- The verdict rule is the product's core promise and every check follows it: Pass needs positive evidence; Needs attention (`fail`) needs a conclusive negative answer; a timeout, a blocked or rate-limited request (401, 403, 407, 408, 425, 429, 451), a 5xx or discovery that could not be completed is Unverified. Do not document or implement exceptions to it.
- The six packages are versioned together; the metapackage requires them with `^1.1`.

## Testing a change

In a Magento installation with the packages installed:

```bash
vendor/bin/phpunit --bootstrap dev/tests/unit/framework/bootstrap.php vendor/qoliber/agent-readiness-*/Test/Unit
cd vendor/qoliber/agent-readiness-audit/Test/Playwright && npm ci && AUDIT_QA_DATABASE=<test db> npx playwright test
```

The Playwright suite changes the database it runs on: only on a test installation, which `AUDIT_QA_DATABASE` must name. See `docs/developer.md#tests`.
