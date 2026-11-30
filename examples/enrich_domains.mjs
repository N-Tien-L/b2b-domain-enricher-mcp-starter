/**
 * Minimal Node.js 18+ client (zero external dependencies) for:
 * https://apify.com/tnlam/b2b-domain-tech-contact-enricher
 *
 * Usage:
 *   APIFY_TOKEN="apify_api_..." node examples/enrich_domains.mjs allbirds.com apify.com linear.app
 */

const token = process.env.APIFY_TOKEN;
if (!token) {
  console.error("Error: set APIFY_TOKEN environment variable first.");
  process.exit(1);
}

const domains = process.argv.slice(2);
const input = {
  domains: domains.length > 0 ? domains : ["allbirds.com", "apify.com", "linear.app"],
  followContactPages: true,
  concurrency: 5,
  timeoutSecs: 12,
};

const url = `https://api.apify.com/v2/acts/tnlam~b2b-domain-tech-contact-enricher/run-sync-get-dataset-items?token=${encodeURIComponent(token)}`;

const res = await fetch(url, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(input),
});

if (!res.ok) {
  console.error(`HTTP ${res.status}: ${await res.text()}`);
  process.exit(1);
}

const items = await res.json();
console.log(JSON.stringify(items, null, 2));
