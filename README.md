<p align="center">
  <img src="./assets/icon.png" alt="B2B Domain Tech-Stack, Email & DNS Enricher" width="128" />
</p>

<p align="center">
  <a href="https://apify.com/tnlam/b2b-domain-tech-contact-enricher"><img src="https://img.shields.io/badge/Apify_Store-Live_v1.1.1-00C853?style=flat-square" alt="Apify Store" /></a>
  <a href="https://registry.modelcontextprotocol.io/v0.1/servers?search=b2b-domain-tech-contact-enricher"><img src="https://img.shields.io/badge/Official_MCP_Registry-Active-2563EB?style=flat-square" alt="Official MCP Registry" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-F59E0B?style=flat-square" alt="MIT License" /></a>
</p>
# B2B Domain Tech-Stack, Email & DNS Enricher — MCP, n8n & Clay Starter Kit

Ready-to-use integration templates (MCP for **Claude Desktop / Cursor**, importable **n8n** workflow JSON, **Clay** HTTP setup, and zero-dependency **Python** & **Node.js** clients) for the proxy-free Apify Actor:

- **Live Apify Store:** https://apify.com/tnlam/b2b-domain-tech-contact-enricher
- **Hosted MCP Endpoint:** `https://mcp.apify.com/?tools=tnlam/b2b-domain-tech-contact-enricher`

Pass a list of public company domains and receive structured JSON with:
- **Public business contacts:** `primaryEmail`, `allEmails` (decodes Cloudflare `data-cfemail`, `[at]`/`&#64;`, `mailto:`, and JSON-LD `@graph`), `phones` (`tel:` + JSON-LD), `address`, `contactUrl`, and social profiles.
- **75+ tech-stack fingerprints:** Shopify/DTC apps (`Gorgias`, `Klaviyo`, `Judge.me`, `Recharge`, `Attentive`, `Triple Whale`, `Klarna`, `Shop Pay`, etc.), WordPress SMB plugins (`Elementor`, `Yoast`, `WooCommerce`, `WP Rocket`, `Gravity Forms`, etc.), and B2B SaaS tools.
- **Zero-cost parallel DNS intelligence:** `MX` email provider (Google Workspace, Microsoft 365, Zoho, Proton, Proofpoint, etc.), `SPF` ESP/SaaS vendors, `TXT` verification signals, and `DMARC` policy — returned even when HTTP hits a WAF challenge.
- **Anti-empty-charge billing (Pay-Per-Event `$0.0025/domain` + `$0.0005` start):** WAF-blocked (`status: "blocked"`), empty JS-only SPA shells (`status: "empty"`), and dead domains (`status: "error"`) are billed **$0**.

---

## Verified 60-Domain Benchmark (`v1.0.6` vs `v1.1.0` / live `v1.1.1`)

Measured on the exact same 60 messy public domains (**20 Shopify/DTC stores**, **15 WordPress SMB sites**, **15 B2B SaaS sites**, **5 strict WAF/bot-protected sites**, **5 dead domains**) at `concurrency=10`, `timeoutSecs=10`:

| Metric (60 Mixed Domains / 55 Live) | `v1.0.6` Baseline | `v1.1.0+` Current | Change |
| --- | --- | --- | --- |
| **DNS Intelligence (MX + SPF + DMARC)** | 0 / 60 (0%) | **55 / 60 (100% of live)** | **+55 domains** (incl. `$0` blocked rows) |
| **Public Emails Extracted** | 18 / 60 (32.7% live) | **23 / 60 (41.8% live)** | **+27.8%** (WordPress SMB: 2 -> 5) |
| **Phone Numbers (`tel:` + JSON-LD)** | 0 / 60 (0%) | **4 / 60 (7.3% live)** | **+4 domains** |
| **Avg Tech Signals (All 60 Domains)** | 3.05 | **4.07** | **+33.4%** |
| **Avg Tech Signals — Shopify/DTC (20)** | 4.00 | **6.30** | **+57.5%** |
| **Avg Tech Signals — WordPress SMB (15)** | 3.40 | **4.40** | **+29.4%** |
| **Explicit `blocked` WAF Rows (`$0` billed)** | 0 (generic `error`) | **6** (`$0` + free DNS) | Transparent fair billing |
| **Billed Rows with Zero Signals** | 0 | **0** | Anti-empty-charge guard |
| **Total Wall Time (60 domains)** | 14.73 s (avg 2,005 ms) | **13.28 s (avg 1,907 ms)** | **9.8% faster** |

> **Honest Limitations:** This Actor is intentionally proxy-free and HTTP-only (256 MB RAM, no headless browser). Sites behind strict Cloudflare Managed Challenges / Akamai / PerimeterX (e.g., G2, Crunchbase, Glassdoor, Indeed) or client-side-only SPAs return `status: "blocked"` or `status: "empty"` at **$0** while still returning free DNS MX/SPF/DMARC intelligence.

---

## Quickstart Templates Included

| Folder / File | Purpose |
| --- | --- |
| [`mcp/claude_desktop_config.json`](./mcp/claude_desktop_config.json) | Local MCP server config for Claude Desktop (`@apify/actors-mcp-server`) |
| [`mcp/cursor_mcp_config.json`](./mcp/cursor_mcp_config.json) | Hosted Apify MCP URL config for Cursor |
| [`n8n/enrich_domains_workflow.json`](./n8n/enrich_domains_workflow.json) | Importable n8n workflow (HTTP Request -> Flatten CRM Columns) |
| [`examples/enrich_domains.py`](./examples/enrich_domains.py) | Zero-dependency Python script that exports UTF-8-BOM CSV |
| [`examples/enrich_domains.mjs`](./examples/enrich_domains.mjs) | Zero-dependency Node.js 18+ script |

---

## 1. Connect via MCP (Claude Desktop / Cursor)

### Option A — Hosted MCP URL (Fastest)
```text
https://mcp.apify.com/?tools=tnlam/b2b-domain-tech-contact-enricher
```

### Option B — Local `claude_desktop_config.json`
Copy [`mcp/claude_desktop_config.json`](./mcp/claude_desktop_config.json) and replace `<YOUR_APIFY_TOKEN>` with your Apify API token.

---

## 2. Import into n8n

1. Download [`n8n/enrich_domains_workflow.json`](./n8n/enrich_domains_workflow.json) and import it in n8n (**Workflows -> Import from File**).
2. Set the `APIFY_TOKEN` environment variable in your n8n instance (or switch to a Header Auth credential).
3. Replace the sample domains node with your Google Sheets / Webhook / CRM trigger and connect the output to your CRM or Google Sheets append node.

---

## 3. Use in Clay (HTTP API / Apify Column)

- **Endpoint:** `POST https://api.apify.com/v2/acts/tnlam~b2b-domain-tech-contact-enricher/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>`
- **Body:**
  ```json
  {
    "domains": ["{{Company Domain}}"],
    "followContactPages": true,
    "concurrency": 1,
    "timeoutSecs": 12
  }
  ```
- Map `contacts.primaryEmail`, `dns.emailProvider`, `dns.spfServices`, `dns.dmarcPolicy`, `techStack`, and `leadReadinessScore` directly into Clay columns.

---

## 4. Run via Python or Node.js

```bash
export APIFY_TOKEN="apify_api_..."
python examples/enrich_domains.py allbirds.com apify.com linear.app
```

```bash
APIFY_TOKEN="apify_api_..." node examples/enrich_domains.mjs allbirds.com apify.com linear.app
```

---

## Compliance & Ethical Use (GDPR / CCPA)

- Reads only publicly accessible website HTML, HTTP headers, and public DNS records — never bypasses logins, CAPTCHAs, WAF challenges, or paywalls.
- Publicly listed individual work emails or phone numbers may constitute personal data under GDPR / UK GDPR / CCPA. Users are responsible for establishing a valid lawful basis and honoring opt-out requests before contacting extracted addresses.

## License

MIT License — see [`LICENSE`](./LICENSE).
