# Troubleshooting

## Composer cannot install the packages

**Cause:** Composer stops with `Your requirements could not be resolved to an installable set of packages.` and lists the requirements that clash. It changes nothing in your project.

- `qoliber/agent-readiness-audit 1.0.0 requires php ~8.3.0 || ~8.4.0 || ~8.5.0 -> your php version (8.2.x) does not satisfy that requirement`: the store runs PHP 8.2 or older.
- `magento/product-community-edition 2.4.7-pN requires league/flysystem ^2.4 -> ... not loaded, because they are affected by security advisories`: Magento 2.4.7 itself requires a `league/flysystem` version that current Composer blocks. It stops any `composer require` on 2.4.7, not only this one.

**Fix:** choose a platform and PHP combination from the [compatibility table](installation.md#compatibility). Mage-OS 4.0 was tested with PHP 8.4 and 8.5, Mage-OS 3.6 with PHP 8.4, and Mage-OS 1.3.1 and 2.3.0 with PHP 8.3. Composer resolves the audit on Magento Open Source 2.4.8, and runtime verification is pending. The audit packages install independently of the MCP SDK, including on Mage-OS projects with Bricklayer.

## AI Readiness is missing from System → Tools

**Cause:** your admin role does not include the **AI Readiness Audit** permission, or the module was enabled without clearing the cache.

**Fix:** add the permission to the role (see [Configuration](configuration.md#who-can-run-audits)), then sign out and in again. If the module was just installed:

```bash
bin/magento module:status Qoliber_AgentReadinessAudit
bin/magento cache:flush
```

## "No active store view has a valid storefront URL"

**Cause:** no store view is enabled, or every enabled store view has a base URL that is not a plain HTTP or HTTPS address. Addresses with a query string, user information or an unusual host name are not offered.

**Fix:** enable the store view and correct its base URLs (see [Which store views can be audited](configuration.md#which-store-views-can-be-audited)).

## "Enable the feature modules to add audit checks"

**Cause:** only the audit package is installed, so there are no checks to run.

**Fix:** install and enable the check packages you need ([Installation](installation.md#install-the-check-packages)), then run `bin/magento setup:upgrade`.

## Most checks are Unverified with "Host did not resolve to an allowed address" or "The host name could not be resolved."

**Cause:** the storefront address resolves to a private, loopback or reserved IP address, such as a staging site on an internal network. The audit only requests public addresses.

**Fix:** audit a store view whose storefront is reachable at a public IP address. A local development store on a `.test` host can be audited when Magento runs in developer mode. "The host name could not be resolved." means no name server in `/etc/resolv.conf` answered: check the server's DNS configuration.

## "Only standard storefront ports are allowed"

**Cause:** the base URL names a port other than 443 for HTTPS or 80 for HTTP.

**Fix:** serve the storefront on the standard port and update the base URL.

## "Redirect is outside the storefront origin or is invalid"

**Cause:** the storefront redirects to another scheme, host or port, for example from `example.com` to `www.example.com` or from HTTP to HTTPS. The audit follows redirects only within the same origin.

**Fix:** set the store view's base URL to the address the storefront finally answers on.

## Checks are Unverified with "Request timed out." or "Audit time limit reached."

**Cause:** a storefront request took longer than 2.5 seconds, or the whole audit reached its 30-second limit before the check ran. An uncached Magento page can be slow on its first request.

**Fix:** warm the page cache by opening the storefront home page, then run the audit again. To give each check more time, open **Customize checks** and run fewer checks at once.

## Checks are Unverified with HTTP 403, 429 or 503 in Audit details

**Cause:** something in front of the storefront turned the audit's requests away: a web application firewall or bot protection (403), rate limiting (429), or a server or maintenance page (503). Such an answer says nothing about what the storefront publishes, so the check reaches no verdict.

**Fix:** allow the Magento server's outbound IP address, or the user agent `Qoliber-AgentReadinessAudit/1.0`, through the firewall or bot protection, then run the audit again. Agents you want to reach the store may be blocked the same way.

## "TLS certificate verification failed."

**Cause:** the storefront's HTTPS certificate is expired, self-signed or does not match the host name.

**Fix:** install a valid certificate for the storefront host. Agents verify certificates too.

## "HTTP connection failed." or "Response exceeded the audit size limit."

**Cause:** the server cannot open a direct connection to the storefront, or a response is larger than 2 MB. The audit does not use an outbound proxy.

**Fix:** allow direct outbound HTTPS from the Magento server to the storefront host. A home page larger than 2 MB cannot be inspected; sitemaps are read from a 256 KB sample and are not affected.

## DNS for AI Discovery is always Unverified

**Cause:** the validating resolver did not answer every query the check needs. One unanswered query is enough: the record it asked for could be the one that qualifies. The check asks Cloudflare's public DNS resolver, so the server must reach `cloudflare-dns.com` over HTTPS. A `.test` host or an IP address is never looked up.

**Fix:** allow outbound HTTPS to `cloudflare-dns.com` and audit the store view's public host name.

## WebMCP is always Unverified

**Cause:** WebMCP tools are registered by JavaScript, so the check needs a browser. Without **Verify WebMCP with Cloudflare** the result is always Unverified; with it, the check still needs a public HTTPS address on port 443 without a query string.

**Fix:** tick **Verify WebMCP with Cloudflare** before running the audit. See [Verify WebMCP with a browser](usage.md#verify-webmcp-with-a-browser).

## "This audit report has expired or is unavailable."

**Cause:** the report link is more than one hour old, or Magento's cache was flushed after the audit. Reports are kept in Magento's cache.

**Fix:** run the audit again and share the new link.

## A check says "The check could not be completed. Magento logged the error."

**Cause:** the check stopped with an error. The other checks still ran.

**Fix:** look for "AI readiness check failed to execute." with the check's ID in `var/log/exception.log`, and [open an issue](https://github.com/qoliber/agent-readiness-audit/issues) with that entry.

## The AI Readiness screen has no styling

**Cause:** the audit's stylesheet was not deployed to the admin static files.

**Fix:** in production mode, deploy the admin static content and flush the cache:

```bash
bin/magento setup:static-content:deploy -a adminhtml
bin/magento cache:flush
```
