# Developer guide

## Architecture

| Module | Package | Responsibility |
|---|---|---|
| `Qoliber_AgentReadinessAudit` | `qoliber/agent-readiness-audit` | The admin screen, the scanner that runs registered checks, the readiness score, report storage and the request transport every check uses |
| `Qoliber_AgentReadinessDiscoverability` | `qoliber/agent-readiness-discoverability` | robots.txt, Sitemap, Link headers and DNS for AI Discovery checks |
| `Qoliber_AgentReadinessContent` | `qoliber/agent-readiness-content` | Markdown negotiation and Search for Agents checks |
| `Qoliber_AgentReadinessBotAccess` | `qoliber/agent-readiness-bot-access` | AI bot rules, Content Signals and Web Bot Auth checks |
| `Qoliber_AgentReadinessCapabilities` | `qoliber/agent-readiness-capabilities` | API Catalog, OAuth, auth.md, MCP Server Card, A2A Agent Card, Agent Skills, WebMCP, ARD and Poppy checks |
| `Qoliber_AgentReadinessCommerce` | `qoliber/agent-readiness-commerce` | x402, MPP, UCP, ACP and AP2 checks |

The audit module works without any check package; each check package depends only on the audit module and registers its checks with the scanner. There are no database tables, events, plugins, cron jobs, CLI commands, REST or GraphQL endpoints.

## Admin routes

All three actions require the `Qoliber_AgentReadinessAudit::scan` resource.

| Route | Method | What it does |
|---|---|---|
| `agent_readiness_audit/index/index` | GET | The audit screen |
| `agent_readiness_audit/index/run` | POST | Validates the store view and check selection, releases the admin session lock, runs the scan, saves the report and redirects with HTTP 303 to the report |
| `agent_readiness_audit/index/report/id/<id>` | GET | Shows a saved report with `Cache-Control: private, no-store` and `Referrer-Policy: no-referrer` |

The report action is listed in `_publicActions`, so its URL carries no session secret key and can be opened by another administrator. Backend authentication and the ACL resource still apply.

## ACL resources

| Resource | Title | Parent |
|---|---|---|
| `Qoliber_AgentReadinessAudit::scan` | AI Readiness Audit | `Magento_Backend::system` → `Magento_Backend::tools` |

The System → Tools → AI Readiness menu entry uses the same resource.

## Report storage

`Qoliber\AgentReadinessAudit\Model\ReportStore` keeps each report as JSON in Magento's default cache, under a random 128-bit hexadecimal ID with the tag `QOLIBER_AGENT_READINESS_REPORT`, for 3,600 seconds. A report larger than 256 KB is not saved; the run action then shows the results directly. Loading validates the stored structure and rejects expired entries.

## Outbound request policy

`Qoliber\AgentReadinessAudit\Model\HttpClient` and `ProbeSession` decide which requests a check can make:

- Only `http` and `https` URLs on the store view's own origin; redirects are followed up to twice, and only within that origin.
- Host names are resolved by `Model\Resolver`, which reads the hosts file and asks the system's name servers directly, so a lookup cannot block for longer than the audit allows. The host must resolve to a public address (IPv4 global range, IPv6 global unicast without Teredo or 6to4), and the connection is pinned to that address, so DNS cannot change between the check and the request.
- Standard ports only, no proxy, TLS verification on. A `.test` host on 127.0.0.1 or ::1 is allowed in developer mode only, with TLS verification off.
- One 30-second budget per audit on the monotonic clock (`Model\TimeBudget`) covers host lookups, every request and the optional browser check. One storefront request may take 2.5 seconds; a check that starts after the budget is spent ends at once as unverified with "Audit time limit reached."
- 2 MB per response body (`getPrefix()` reads a 256 KB sample instead), 64 KB of headers.
- Fixed external requests: Cloudflare DNS over HTTPS (`cloudflare-dns.com`) for DNS names under a public store host, Coinbase's public x402 discovery list for public HTTPS stores, and isitagentready.com only when the administrator ticks Verify WebMCP with Cloudflare.

## The verdict rule

Every check follows one rule, and new checks should too:

| Status | When |
|---|---|
| `PASS` | Positive evidence: the document, header, record or response the check looks for, valid |
| `FAIL` | A conclusive negative answer: the storefront answered with a 404, a 410, another 4xx, or a document that is missing or invalid |
| `WARNING` | The item is available but incomplete, or served in a way that can cause problems |
| `UNVERIFIED` | No verdict: a timeout, a refused or failed connection, a blocked or rate-limited request (401, 403, 407, 408, 425, 429, 451), a server error (5xx), or discovery that could not be completed |
| `INFORMATIONAL` | Worth knowing, not a problem |

`Response::inconclusive()` is true for exactly the responses that cannot settle a verdict, and `Response::reason()` describes them for the evidence. If a check reads several sources (robots.txt, the storefront page, DNS) and one of them was inconclusive, it may still pass on what it found, but it must not fail: the source it could not read may hold what passes.

## Add your own checks

Implement `Qoliber\AgentReadinessAudit\Api\CheckGroupInterface`. The group declares its heading and each check: a stable ID, the label shown in Customize checks and the report, whether it is optional (counted separately, never part of the score), and the callable that runs it.

```php
use Qoliber\AgentReadinessAudit\Api\CheckDefinition;
use Qoliber\AgentReadinessAudit\Api\CheckGroupInterface;
use Qoliber\AgentReadinessAudit\Api\CheckResult;
use Qoliber\AgentReadinessAudit\Api\ProbeInterface;

class Checks implements CheckGroupInterface
{
    public function getLabel(): string
    {
        return 'Agent guides';
    }

    public function getChecks(): array
    {
        return [new CheckDefinition('llms_txt', 'llms.txt', true, $this->llmsTxt(...))];
    }

    public function llmsTxt(ProbeInterface $probe): CheckResult
    {
        $response = $probe->get('/llms.txt');
        if ($response->inconclusive()) {
            return new CheckResult('llms.txt', CheckResult::UNVERIFIED, 'The request could not be completed.', true, [$response->reason()]);
        }

        return $response->ok()
            ? new CheckResult('llms.txt', CheckResult::PASS, 'llms.txt is published.', true)
            : new CheckResult('llms.txt', CheckResult::FAIL, 'No llms.txt was found.', true, [], 'Publish /llms.txt.');
    }
}
```

Register the group under its ID in your module's `etc/di.xml`, and add `Qoliber_AgentReadinessAudit` to its `module.xml` sequence:

```xml
<type name="Qoliber\AgentReadinessAudit\Model\Scanner">
    <arguments>
        <argument name="providers" xsi:type="array">
            <item name="agent_guides" xsi:type="object">Vendor\Module\Model\Checks</item>
        </argument>
    </arguments>
</type>
```

- The scanner takes each check's label and scoring from its `CheckDefinition`, whatever the `CheckResult` says, so Customize checks, the report and the result recorded for a check that throws always agree.
- Check IDs are global: lowercase letters, digits and underscores. A duplicate ID is skipped and logged as a warning.
- The `CheckResult` arguments are the label, the status, the summary, whether the check is optional, evidence lines and a recommendation. A check that fails or warns should always give a recommendation.
- An exception in a check, or a result with an unknown status, is caught and logged as "AI readiness check failed to execute."; the report shows that check as Unverified.
- The five built-in groups are `discoverability`, `content`, `bot_access`, `capabilities` and `commerce`. Other groups are shown after them, under the heading `getLabel()` returns.
- Providers written for 1.0 against the deprecated `CheckProviderInterface` (IDs mapped to callables) still run, labelled from their IDs and counted as core checks.

### ProbeInterface

| Method | Returns |
|---|---|
| `get(string $pathOrUrl, array $headers = [])` | `Response` for a path or same-origin URL; identical requests in one audit are made once |
| `getPrefix(string $pathOrUrl)` | `Response` with at most the first 256 KB of the body, and `truncated` set when it was cut |
| `page(array $headers = [])` | `Response` for the store view's base URL |
| `dnsAvailable()` | Whether DNS discovery applies: false for IP addresses and local names such as `.test` |
| `dns(string $name, string $type)` | DNS over HTTPS JSON for `SVCB`, `HTTPS`, `TXT`, `SRV` or `DS` records under the store's host; an empty array when the query did not complete |
| `x402Bazaar()` | One page of Coinbase's public x402 catalog for a public HTTPS store, or null |
| `webMcp()` | Tool names a browser observed, an empty list for none, or null without a browser result |
| `baseUrl()`, `hostname()` | The audited base URL and its host |

`Response` exposes `status`, `body`, `url`, `error` and `truncated`, plus `header()`, `json()`, `ok()`, `inconclusive()` and `reason()`. A failed request has status `0` and an `error` message. `Model\LinkHeader::parse()` reads RFC 8288 `Link` headers, including extended parameters such as `title*`.

## Tests

### Unit tests

Each package's `Test/Unit` runs with Magento's unit test bootstrap from the Magento root:

```bash
vendor/bin/phpunit --bootstrap dev/tests/unit/framework/bootstrap.php vendor/qoliber/agent-readiness-*/Test/Unit
```

Every check package has a `VerdictMatrixTest`: each check must pass on a storefront that publishes what it looks for, fail on one that does not (or on an invalid document), and stay unverified on 503, 429, 403 and a timeout. They use `Qoliber\AgentReadinessAudit\Test\Unit\Fixture\FakeProbe`, a `ProbeInterface` that answers from fixtures; use it to test your own checks:

```php
$probe = (new FakeProbe())->on('/llms.txt', status: 200, body: '# Store', headers: ['Content-Type' => 'text/markdown']);
self::assertSame(CheckResult::PASS, (new Checks())->llmsTxt($probe)->status);
self::assertSame(CheckResult::UNVERIFIED, (new Checks())->llmsTxt(FakeProbe::unreachable(FakeProbe::response(503)))->status);
```

### Playwright suite

The audit package ships its acceptance suite in `Test/Playwright`. It signs in to Magento Admin with two temporary administrators, runs audits and reads the report, checks access control, and runs the scanner against six loopback HTTPS test storefronts: one that publishes everything, one slightly wrong, one empty, one that turns the audit away with 503, 429 and 403, one slower than the audit allows, and one whose report is too large to save.

```bash
cd vendor/qoliber/agent-readiness-audit/Test/Playwright
npm ci && npx playwright install chromium
AUDIT_QA_DATABASE=<your test database name> npx playwright test
```

- Run it on a test installation only. It creates and removes administrators, roles and store views, and refuses any database except the one `AUDIT_QA_DATABASE` names.
- The test storefronts are reached as a `.test` host name that must resolve to 127.0.0.1: the store's own host when it is one, otherwise `agent-readiness-qa.test` (add it to `/etc/hosts`) or `AUDIT_QA_STOREFRONT_HOST`. The audit reaches them only in developer mode; in production mode the suite checks that it refuses them.
- The suite finds the Magento root above it, or uses `MAGENTO_ROOT`, and keeps its state in `var/qoliber-qa`. An exclusive lock there stops two runs from overlapping, and the next run removes what an interrupted one left.
- Each installed check package declares, in its own `Test/Playwright/verdicts.json`, what each of its checks reports on each test storefront. A check package of your own can do the same; the suite reads every installed one.
- `AUDIT_QA_LIVE=1` audits a public storefront instead (`AUDIT_QA_PUBLIC_STOREFRONT`, `https://qoliber.com/` by default), and `AUDIT_QA_CLOUDFLARE=1` adds the Cloudflare browser check. These switches accept only `1`.
