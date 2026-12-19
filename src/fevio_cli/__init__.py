"""fevio: look up companies from the command line."""
from __future__ import annotations

import argparse
import json
import sys
from typing import List, Optional

from fevio import Fevio, FevioError

__version__ = "0.1.0"


def main(argv: Optional[List[str]] = None, client: Optional[Fevio] = None) -> int:
    ap = argparse.ArgumentParser(prog="fevio", description="Company data from Fevio. Key from FEVIO_API_KEY.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("company", help="register profile of one company")
    c.add_argument("number", help="UK company number, Romanian CUI, or cc:id on --site co (ro:1590082)")
    s = sub.add_parser("search", help="search companies by name or number")
    s.add_argument("query")
    s.add_argument("--page", type=int)
    s.add_argument("--per-page", type=int)
    for p in (c, s):
        p.add_argument("--site", choices=["uk", "ro", "co"], default="uk")
    a = ap.parse_args(argv)

    fv = client or Fevio(site=a.site)
    if not fv.api_key:
        print("Set FEVIO_API_KEY (create a key under Account > API keys).", file=sys.stderr)
        return 2
    try:
        if a.cmd == "company":
            out = fv.company(a.number)
        else:
            out = fv.search(a.query, page=a.page, per_page=a.per_page)
    except FevioError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
