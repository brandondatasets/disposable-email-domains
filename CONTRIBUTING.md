# Contributing

Contributions are welcome. Please keep changes small, verifiable, and consistent with the dataset schema.

Before opening a pull request:

1. Update `data/disposable-email-domains.csv` or `data/free-email-providers.csv` (all domains must be lowercase, trimmed, and unique).
2. Run `python scripts/export_json.py`.
3. Run `python scripts/generate_stats.py`.
4. Run `python scripts/validate.py` to verify domain syntax, sorting, and zero overlap between blocklist and allowlist.
5. Document any source or methodology changes in `docs/schema.md`.

When adding or removing domains, provide evidence verifying whether the domain issues throwaway public inboxes or legitimate personal mailboxes.
