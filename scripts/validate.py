#!/usr/bin/env python3
"""Validate disposable email blocklist and free email provider allowlist datasets."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
BLOCKLIST_CSV = DATA_DIR / "disposable-email-domains.csv"
ALLOWLIST_CSV = DATA_DIR / "free-email-providers.csv"

REQUIRED_FIELDS = ["domain", "list_type", "category", "provider"]
DOMAIN_RE = re.compile(r"^[a-z0-9]([a-z0-9-]*[a-z0-9])?(\.[a-z0-9]([a-z0-9-]*[a-z0-9])?)+$")
BLOCKLIST_CATEGORIES = {"temporary-inbox", "forwarding-alias", "typo-trap", "placeholder", "reserved-test"}
ALLOWLIST_CATEGORIES = {"webmail", "privacy-mail", "isp-mail", "privacy-relay"}


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    sys.exit(1)


def validate_file(path: Path, expected_list_type: str, valid_categories: set[str], errors: list[str]) -> set[str]:
    if not path.exists():
        fail(f"Missing dataset: {path}")

    seen: set[str] = set()
    prev_domain = ""

    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames != REQUIRED_FIELDS:
            fail(f"{path.name}: expected header {REQUIRED_FIELDS}, found {reader.fieldnames}")

        for row_num, row in enumerate(reader, start=2):
            domain = row["domain"].strip()
            list_type = row["list_type"].strip()
            category = row["category"].strip()
            provider = row["provider"].strip()

            if domain != row["domain"] or domain != domain.lower():
                errors.append(f"{path.name} row {row_num}: domain {row['domain']!r} must be lowercase and trimmed")
            if not DOMAIN_RE.fullmatch(domain):
                errors.append(f"{path.name} row {row_num}: invalid domain syntax {domain!r}")
            if domain in seen:
                errors.append(f"{path.name} row {row_num}: duplicate domain {domain!r}")
            if prev_domain and domain < prev_domain:
                errors.append(f"{path.name} row {row_num}: domains not sorted alphabetically ({domain!r} after {prev_domain!r})")
            prev_domain = domain

            if list_type != expected_list_type:
                errors.append(f"{path.name} row {row_num}: expected list_type {expected_list_type!r}, got {list_type!r}")
            if category not in valid_categories:
                errors.append(f"{path.name} row {row_num}: invalid category {category!r}")
            if not provider:
                errors.append(f"{path.name} row {row_num}: missing provider")
            if provider != row["provider"]:
                errors.append(f"{path.name} row {row_num}: provider has leading or trailing whitespace")

            seen.add(domain)

    return seen


def main() -> None:
    errors: list[str] = []
    blocklist_domains = validate_file(BLOCKLIST_CSV, "blocklist", BLOCKLIST_CATEGORIES, errors)
    allowlist_domains = validate_file(ALLOWLIST_CSV, "allowlist", ALLOWLIST_CATEGORIES, errors)

    overlap = sorted(blocklist_domains & allowlist_domains)
    if overlap:
        errors.append(f"overlap detected between blocklist and allowlist: {', '.join(overlap[:20])}")

    if errors:
        for error in errors[:100]:
            print(f"ERROR: {error}")
        sys.exit(1)

    print(
        f"Validated {len(blocklist_domains)} blocklist domains and "
        f"{len(allowlist_domains)} allowlist domains with zero overlap."
    )


if __name__ == "__main__":
    main()
