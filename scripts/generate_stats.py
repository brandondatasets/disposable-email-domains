#!/usr/bin/env python3
"""Generate summary statistics for the disposable email domains and free providers dataset."""

from __future__ import annotations

import csv
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
BLOCKLIST_CSV = DATA_DIR / "disposable-email-domains.csv"
ALLOWLIST_CSV = DATA_DIR / "free-email-providers.csv"
STATS_PATH = DATA_DIR / "stats.json"


def main() -> None:
    with BLOCKLIST_CSV.open("r", encoding="utf-8", newline="") as fh:
        b_rows = list(csv.DictReader(fh))
    with ALLOWLIST_CSV.open("r", encoding="utf-8", newline="") as fh:
        a_rows = list(csv.DictReader(fh))

    stats = {
        "blocklist_count": len(b_rows),
        "allowlist_count": len(a_rows),
        "total_domain_count": len(b_rows) + len(a_rows),
        "field_count": len(b_rows[0]) if b_rows else 0,
        "blocklist_category_counts": dict(sorted(Counter(r["category"] for r in b_rows).items())),
        "allowlist_category_counts": dict(sorted(Counter(r["category"] for r in a_rows).items())),
        "generated_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
    }
    STATS_PATH.write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {STATS_PATH}")


if __name__ == "__main__":
    main()
