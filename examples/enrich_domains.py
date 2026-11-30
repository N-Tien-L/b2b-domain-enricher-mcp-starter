"""
Minimal zero-dependency Python client for the Apify Actor:
https://apify.com/tnlam/b2b-domain-tech-contact-enricher

Usage:
  export APIFY_TOKEN="apify_api_..."
  python examples/enrich_domains.py allbirds.com apify.com linear.app
"""

import csv
import json
import os
import sys
import urllib.parse
import urllib.request

ACTOR_ID = "tnlam~b2b-domain-tech-contact-enricher"


def enrich_domains(domains: list[str], token: str) -> list[dict]:
    query = urllib.parse.urlencode({"token": token})
    url = f"https://api.apify.com/v2/acts/{ACTOR_ID}/run-sync-get-dataset-items?{query}"
    payload = json.dumps({
        "domains": domains,
        "followContactPages": True,
        "concurrency": 5,
        "timeoutSecs": 12,
    }).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode("utf-8"))


def export_csv(items: list[dict], out_path: str = "enriched_domains.csv") -> None:
    fieldnames = [
        "domain",
        "status",
        "primaryEmail",
        "phones",
        "emailProvider",
        "spfServices",
        "dmarcPolicy",
        "techStack",
        "linkedin",
        "leadReadinessScore",
    ]
    with open(out_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for item in items:
            contacts = item.get("contacts") or {}
            dns = item.get("dns") or {}
            socials = item.get("socials") or {}
            writer.writerow({
                "domain": item.get("domain", ""),
                "status": item.get("status", ""),
                "primaryEmail": contacts.get("primaryEmail") or "",
                "phones": "; ".join(contacts.get("phones") or []),
                "emailProvider": dns.get("emailProvider") or "",
                "spfServices": "; ".join(dns.get("spfServices") or []),
                "dmarcPolicy": dns.get("dmarcPolicy") or "",
                "techStack": "; ".join(item.get("techStack") or []),
                "linkedin": socials.get("linkedin") or "",
                "leadReadinessScore": item.get("leadReadinessScore", 0),
            })


def main() -> None:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Error: set APIFY_TOKEN environment variable first.")
    domains = sys.argv[1:] or ["allbirds.com", "apify.com", "linear.app"]
    items = enrich_domains(domains, token)
    export_csv(items)
    print(f"Enriched {len(items)} domains -> enriched_domains.csv")


if __name__ == "__main__":
    main()
