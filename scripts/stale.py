"""List the rows checked longest ago: python scripts/stale.py [N]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib import all_rows, load_all  # noqa: E402

n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
rows = [(str(r.get("last_checked", "")), where, r) for where, r in all_rows(load_all())
        if not where.startswith("sources/")]
for checked, where, r in sorted(rows, key=lambda x: x[0])[:n]:
    label = r.get("name") or " · ".join(list((r.get("cells") or {}).values())[:2])
    print(f"{checked}  {r['id']}  ({where})  {label[:70]}")
