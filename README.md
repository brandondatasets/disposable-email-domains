# Disposable Email Domains & Free Email Providers Dataset

[![Support Open Work](https://img.shields.io/badge/Support-Open%20Work-0A0A0A?style=flat&logo=github)](https://github.com/brandonhimpfen/support) 
[![GitHub Sponsor](https://srv-cdn.himpfen.io/badges/github/github-flat.svg)](https://github.com/sponsors/brandonhimpfen) 
[![Buy Me a Coffee](https://srv-cdn.himpfen.io/badges/buymeacoffee/buymeacoffee-flat.svg)](https://buymeacoffee.com/brandonhimpfen) 
[![Ko-Fi](https://srv-cdn.himpfen.io/badges/kofi/kofi-flat.svg)](https://ko-fi.com/brandonhimpfen) 
[![PayPal](https://srv-cdn.himpfen.io/badges/paypal/paypal-flat.svg)](https://paypal.me/brandonhimpfen)

Cleaned, normalized plain-text, CSV, and JSON blocklists of disposable/temporary email domains paired with a disjoint allowlist of legitimate free webmail, ISP, and privacy-relay providers for signup validation and B2B lead routing.

## Dataset Files

| File | Description |
|---|---|
| `data/disposable-email-domains.txt` | Sorted plain-text blocklist of throwaway and temporary email domains (one domain per line). |
| `data/disposable-email-domains.json` | Sorted JSON string array of disposable email domains for `O(1)` `Set` initialization. |
| `data/disposable-email-domains.csv` | Canonical blocklist CSV with `domain`, `list_type`, `category`, and `provider`. |
| `data/disposable-email-domains-detailed.json` | Structured JSON array of disposable domains with classification metadata. |
| `data/disposable-email-domains.dat` | Pipe-delimited blocklist export. |
| `data/free-email-providers.txt` | Sorted plain-text allowlist of legitimate free consumer webmail, ISP, and privacy-relay providers. |
| `data/free-email-providers.json` | Sorted JSON string array of legitimate free email providers. |
| `data/free-email-providers.csv` | Canonical allowlist CSV with `domain`, `list_type`, `category`, and `provider`. |
| `data/free-email-providers-detailed.json` | Structured JSON array of legitimate free email providers with metadata. |
| `data/free-email-providers.dat` | Pipe-delimited allowlist export. |
| `data/email-validation-lists.json` | Combined JSON object (`{"blocklist": [...], "allowlist": [...]}`) for single-file ingestion. |
| `data/stats.json` | Dataset summary counts and category distributions. |

## Fields

| Field | Description |
|---|---|
| `domain` | Normalized lowercase ASCII/punycode domain name (e.g., `10minutemail.com`, `gmail.com`). |
| `list_type` | `blocklist` (disposable/temporary domains) or `allowlist` (legitimate free/consumer providers). |
| `category` | Domain classification (`temporary-inbox`, `forwarding-alias`, `typo-trap`, `placeholder`, `reserved-test`, `webmail`, `privacy-mail`, `isp-mail`, `privacy-relay`). |
| `provider` | Service or operator label associated with the domain. |

## Current Size

- **Blocklist (`disposable-email-domains`)**: **731** unique throwaway, temporary-inbox, forwarding-alias, and synthetic test domains.
- **Allowlist (`free-email-providers`)**: **136** unique consumer webmail, ISP, privacy-mail, and privacy-relay domains (guaranteed zero overlap with the blocklist).

## Signup Validation Usage

### Python

```python
import json
from pathlib import Path

lists = json.loads(Path("data/email-validation-lists.json").read_text(encoding="utf-8"))
BLOCKLIST = set(lists["blocklist"])
ALLOWLIST = set(lists["allowlist"])

def classify_email(email: str) -> str:
    domain = email.strip().rsplit("@", 1)[-1].lower()
    parts = domain.split(".")
    # Check exact domain and parent domains (e.g., sub.mailinator.com -> mailinator.com)
    for i in range(len(parts) - 1):
        candidate = ".".join(parts[i:])
        if candidate in BLOCKLIST:
            return "disposable"
        if candidate in ALLOWLIST:
            return "free-provider"
    return "custom-or-corporate"
```

### JavaScript / Node.js

```javascript
import fs from "node:fs";

const { blocklist, allowlist } = JSON.parse(
  fs.readFileSync("data/email-validation-lists.json", "utf8")
);
const BLOCKLIST = new Set(blocklist);
const ALLOWLIST = new Set(allowlist);

export function classifyEmail(email) {
  const domain = email.trim().split("@").pop().toLowerCase();
  const parts = domain.split(".");
  for (let i = 0; i < parts.length - 1; i++) {
    const candidate = parts.slice(i).join(".");
    if (BLOCKLIST.has(candidate)) return "disposable";
    if (ALLOWLIST.has(candidate)) return "free-provider";
  }
  return "custom-or-corporate";
}
```

## Validation

Run the validation script before publishing changes:

```bash
python scripts/validate.py
```

The script verifies lowercase trimming, RFC domain syntax, alphabetical sorting, valid categories, and zero overlap between `disposable-email-domains.csv` and `free-email-providers.csv`.

## Citation

Citation metadata is available in `CITATION.cff`.

## License

This project is licensed under the MIT License.
