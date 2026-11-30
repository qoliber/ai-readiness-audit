# Usage

AI Readiness Audit has one admin screen. You start an audit there, and the report opens on the same screen when the audit finishes. This page follows that order.

## Run an audit

**Where it lives:** System → Tools → AI Readiness.

**Before you start:** your admin role includes the **AI Readiness Audit** permission, and the store view you want to audit is enabled and has a public storefront address. Both are described in [Configuration](configuration.md).

### Start a full audit

1. Go to **System → Tools → AI Readiness**.
2. In **Store view**, choose the store view to audit. Each entry shows the website, the store view and the storefront address that will be audited.

   ![The AI Readiness screen with the store view list, Customize checks, the Verify WebMCP with Cloudflare option and the Run audit button](images/admin-ai-readiness.png)

3. Click **Run audit**. Every installed check is selected unless you change the selection.
4. The audit takes up to 30 seconds. The report then opens below the form, and its address becomes the report link (see [Read the report](#read-the-report)).

### Run only some checks

1. Under the store view, open **Customize checks**. The checks are grouped as they are in the report: Discoverability, Content accessibility, Bot access control, API, authentication and agent discovery, and Agentic commerce.
2. Clear the checks you do not want to run, so that only the ones you need stay selected.

   ![Customize checks open, with robots.txt and Agent Payments Protocol (AP2) selected and every other check cleared](images/admin-ai-readiness-checks.png)

3. Click **Run audit**. The report lists only the checks you selected.

After the audit, the form keeps your selection, so you can run the same checks again. A readiness level needs certain checks to have run (see [The readiness level](#the-readiness-level)); with a small selection the report says "More check results are needed to verify a readiness level."

### Verify WebMCP with a browser

WebMCP tools are registered by JavaScript in the page, so only a browser can see them. The audit cannot run a browser itself.

1. Tick **Verify WebMCP with Cloudflare** before you click **Run audit**.
2. The audit asks Cloudflare's isitagentready.com scanner to load your storefront in a browser and reports the tools it found.

This sends the store view's public storefront address to isitagentready.com, so it is off until you tick it, for every audit. It works only for a public HTTPS address on port 443 without a query string. Without it, the WebMCP check is reported as Unverified.

### Good to know

- **The audit only reads.** It sends read requests to the storefront and never changes your store.
- **The storefront must be public.** Addresses that resolve to a private, loopback or reserved IP address, or that use a non-standard port, are refused before any request is sent.
- **Two services outside your store take part.** DNS for AI Discovery and Agentic Resource Discovery query Cloudflare's public DNS resolver for your discovery DNS names. For a public HTTPS store that shows no x402 payment challenge, the x402 check reads one page of Coinbase's public x402 catalog without sending your store address. The screen says so under the Cloudflare option.

## Read the report

**Where it lives:** System → Tools → AI Readiness. The AI Readiness report opens on that screen when an audit finishes, and at its report link.

### The readiness score

1. Look at the summary at the top of the report.

   ![The report summary with a 100% readiness score, 10 of 10 verified core checks passed, verified level 5 Agent-Native, and totals per outcome for core and optional checks](images/admin-ai-readiness-report.png)

2. The **readiness score** is the share of core checks that passed, out of the core checks that reached a verdict. A warning counts as not passed. Optional, informational and unverified results, and checks you did not select, are left out of the score.
3. The totals table counts every outcome for core and optional checks: Pass, Needs attention, Warning, Unverified and Informational.

### The readiness level

The level shows how far along the store is, from 0 to 5. Each level needs the one before it.

| Level | Name | What it takes |
|---|---|---|
| 0 | Not Ready | Fewer than two of robots.txt, Sitemap and Link headers pass |
| 1 | Basic Web Presence | At least two of robots.txt, Sitemap and Link headers pass |
| 2 | Bot-Aware | AI bot rules and Content Signals both pass |
| 3 | Agent-Readable | Markdown negotiation passes |
| 4 | Agent-Integrated | At least one of MCP Server Card, A2A Agent Card, Agent Skills index and API Catalog passes |
| 5 | Agent-Native | Two of these three: Web Bot Auth passes; all four of the level 4 checks pass; at least one of OAuth / OIDC discovery, OAuth Protected Resource and Auth.md agent registration passes |

The report shows **Verified level** only when the results settle it. If a check the level depends on was not selected or is Unverified, the report says that more check results are needed.

### Work through the results

1. Below the summary, the results are grouped by area. Each row has the check, its status and what was found.

   ![The Discoverability results: robots.txt, Sitemap and Link headers passed, and DNS for AI Discovery unverified with its recommendation](images/admin-ai-readiness-results.png)

2. Read the status:

   | Status | Meaning |
   |---|---|
   | Pass | The storefront publishes what the check looks for. |
   | Needs attention | It was checked, and it is missing or invalid. |
   | Warning | It is available, but incomplete or served in a way that can cause problems. |
   | Unverified | The check reached no verdict: a request timed out, was blocked or rate limited (for example HTTP 403 or 429), the server failed (5xx), or discovery could not be completed. Unverified results never lower the score. |
   | Informational | Worth knowing, but not a problem. Web Bot Auth reports this when no key directory is published. |

3. Checks marked **(Optional)** cover features that only some stores offer, such as OAuth or payment protocols. They are counted separately and never lower the score.
4. Under the finding, a recommendation says what to publish or change.

What each check looks for is on its module page: [Discoverability](modules/agent-readiness-discoverability.md), [Content accessibility](modules/agent-readiness-content.md), [Bot access control](modules/agent-readiness-bot-access.md), [API, authentication and agent discovery](modules/agent-readiness-capabilities.md) and [Agentic commerce](modules/agent-readiness-commerce.md).

### Pass the first checks with Magento's robots.txt

Magento writes robots.txt from its own settings, and that is enough for three checks: robots.txt, AI bot rules and Content Signals.

1. Go to **Content → Design → Configuration** and edit the row for the store view's website.
2. Open **Search Engine Robots** and add your rules to **Edit custom instruction of robots.txt File**, for example:

   ```text
   User-agent: *
   Disallow: /checkout/
   Content-Signal: search=yes, ai-input=yes, ai-train=no
   ```

3. Save, and run the audit again. The three checks pass.

For Markdown negotiation, Qoliber's [Markdown Content](https://github.com/qoliber/markdown-content) module answers agents with a Markdown version of each page; with it enabled for the store view, the check passes.

### See how a result was reached

1. In a result row, open **Audit details**.

   ![Audit details for Search for Agents: the time the check took, its four storefront requests with their HTTP status and duration, and the evidence lines](images/admin-ai-readiness-details.png)

2. It shows how long the check took and each request it made to the storefront, with the HTTP status, the time it took or "Reused" when an earlier check already made the same request.
3. Query strings are left out of the listed addresses, and error messages such as "Request timed out." explain an Unverified result.

### Share the report

1. In the report header, copy **Report link**.

   ![The report header with the scanned address and time, the Report link, and the note that it is available for one hour to admins with audit permission](images/admin-ai-readiness-report-link.png)

2. Anyone with the **AI Readiness Audit** permission can open it for one hour after the audit. Opening it shows the saved results; it does not audit the storefront again.
3. Signed-out visitors are sent to the admin sign-in page, and administrators without the permission are denied.

### Good to know

- **Each audit has 30 seconds.** They cover DNS lookups, every storefront request and the optional browser check. A check that cannot finish in time is reported as Unverified, not as Needs attention, and the report is still complete. Running fewer checks gives each of them more time.
- **Each storefront request may take up to 2.5 seconds.** A slow, uncached storefront page can time out; run the audit when your page cache is warm.
- **Reports are kept in Magento's cache.** Flushing the cache removes them, and the report link then says the report has expired or is unavailable.
