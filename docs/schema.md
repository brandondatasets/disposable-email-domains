# Dataset Schema

## Primary Files

- `data/disposable-email-domains.csv` (Blocklist): Throwaway, temporary, and synthetic test email domains.
- `data/free-email-providers.csv` (Allowlist): Legitimate consumer webmail, ISP mailbox, and privacy-relay domains.

| Field | Type | Description |
|---|---:|---|
| `domain` | string | Lowercase, ASCII/punycode domain name without leading `@` or trailing dots. |
| `list_type` | string | `blocklist` (disposable/temporary) or `allowlist` (legitimate free/consumer provider). |
| `category` | string | Domain classification (`temporary-inbox`, `forwarding-alias`, `typo-trap`, `placeholder`, `reserved-test`, `webmail`, `privacy-mail`, `isp-mail`, `privacy-relay`). |
| `provider` | string | Service or operator label associated with the domain. |

## Derived Exports

- `data/disposable-email-domains.txt`: Sorted, newline-delimited plain-text blocklist for `O(1)` set lookups.
- `data/disposable-email-domains.json`: Sorted JSON string array of disposable domains.
- `data/disposable-email-domains-detailed.json`: Structured JSON array with `domain`, `list_type`, `category`, and `provider`.
- `data/free-email-providers.txt`: Sorted, newline-delimited plain-text allowlist of legitimate free email providers.
- `data/free-email-providers.json`: Sorted JSON string array of legitimate free email providers.
- `data/free-email-providers-detailed.json`: Structured JSON array of legitimate free email providers with metadata.
- `data/email-validation-lists.json`: Combined JSON object containing `blocklist` and `allowlist` arrays for single-file ingestion.
