#!/usr/bin/env python3
"""Export CSV blocklist and allowlist datasets to plain-text, JSON, and DAT formats."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"

BLOCKLIST_CSV = DATA_DIR / "disposable-email-domains.csv"
ALLOWLIST_CSV = DATA_DIR / "free-email-providers.csv"


def load_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        return list(reader.fieldnames or []), list(reader)


def main() -> None:
    b_fields, b_rows = load_csv(BLOCKLIST_CSV)
    a_fields, a_rows = load_csv(ALLOWLIST_CSV)

    b_domains = [r["domain"] for r in b_rows]
    a_domains = [r["domain"] for r in a_rows]

    # Plain-text lists (one domain per line)
    (DATA_DIR / "disposable-email-domains.txt").write_text("\n".join(b_domains) + "\n", encoding="utf-8")
    (DATA_DIR / "free-email-providers.txt").write_text("\n".join(a_domains) + "\n", encoding="utf-8")

    # Flat JSON string arrays (for fast Set() initialization)
    (DATA_DIR / "disposable-email-domains.json").write_text(
        json.dumps(b_domains, indent=2) + "\n", encoding="utf-8"
    )
    (DATA_DIR / "free-email-providers.json").write_text(
        json.dumps(a_domains, indent=2) + "\n", encoding="utf-8"
    )

    # Detailed metadata JSON arrays
    (DATA_DIR / "disposable-email-domains-detailed.json").write_text(
        json.dumps(b_rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (DATA_DIR / "free-email-providers-detailed.json").write_text(
        json.dumps(a_rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    # Combined signup validation JSON payload
    combined = {
        "blocklist": b_domains,
        "allowlist": a_domains,
    }
    (DATA_DIR / "email-validation-lists.json").write_text(
        json.dumps(combined, indent=2) + "\n", encoding="utf-8"
    )

    # Pipe-delimited DAT exports
    for dat_path, fields, rows in [
        (DATA_DIR / "disposable-email-domains.dat", b_fields, b_rows),
        (DATA_DIR / "free-email-providers.dat", a_fields, a_rows),
    ]:
        with dat_path.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=fields, delimiter="|", lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)

    print(f"Exported {len(b_domains)} blocklist domains and {len(a_domains)} allowlist domains.")


if __name__ == "__main__":
    main()
