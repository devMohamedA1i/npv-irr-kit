"""CLI for fin-npv-irr-kit."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .core import irr, npv, payback_period, xirr


def build_parser():
    p = argparse.ArgumentParser(
        prog="fin-npv-irr-kit", description="Valuation metrics for a cash-flow series."
    )
    p.add_argument("--cashflows", required=True, help="JSON list of amounts")
    p.add_argument("--dates", default=None, help="JSON ISO dates aligned with cashflows (for XIRR)")
    p.add_argument("--rate", type=float, default=0.1)
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        cashflows = json.loads(args.cashflows)
        result = {
            "npv": npv(args.rate, cashflows),
            "irr": irr(cashflows),
            "payback": payback_period(cashflows),
            "discounted_payback": payback_period(cashflows, rate=args.rate),
        }
        if args.dates:
            result["xirr"] = xirr(cashflows, json.loads(args.dates))
        print(json.dumps(result, indent=2) if args.json else result)
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
