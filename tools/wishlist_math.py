#!/usr/bin/env python3
"""Launch wishlist/sales estimator with explicit, editable assumptions.

WARNING: conversion rates and platform economics drift yearly. The defaults
below are flagged starting assumptions from unverified research notes, not
facts. Re-verify against current primary sources before committing money or
dates, and always read the sensitivity table, not just the headline number.

Examples:
  python3 tools/wishlist_math.py --target-net 30000 --price 19.99
  python3 tools/wishlist_math.py --wishlists 8000 --price 19.99 --conversion 0.10
"""
import argparse
import math
import sys


def net_per_copy(price, discount=0.10, platform_cut=0.30, adjustments=0.0):
    """Net revenue per copy after discount, platform cut, VAT/refund/regional adj."""
    return price * (1 - discount) * (1 - platform_cut) * (1 - adjustments)


def wishlists_needed(target_net, price, conversion, discount=0.10,
                     platform_cut=0.30, adjustments=0.0):
    if conversion <= 0:
        raise ValueError("conversion must be > 0")
    npc = net_per_copy(price, discount, platform_cut, adjustments)
    if npc <= 0:
        raise ValueError("net per copy must be > 0; check price/discount/cut")
    return math.ceil(target_net / (conversion * npc))


def expected_outcome(wishlists, price, conversion, discount=0.10,
                     platform_cut=0.30, adjustments=0.0):
    sales = wishlists * conversion
    return {"expected_sales": sales,
            "expected_net": sales * net_per_copy(
                price, discount, platform_cut, adjustments)}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--price", type=float, required=True)
    p.add_argument("--target-net", type=float,
                   help="target net revenue; computes wishlists needed")
    p.add_argument("--wishlists", type=float,
                   help="launch wishlists; computes expected sales/net")
    p.add_argument("--conversion", type=float, default=0.105,
                   help="wishlist-to-sale conversion in the window "
                        "(default 0.105: UNVERIFIED research-note assumption)")
    p.add_argument("--discount", type=float, default=0.10)
    p.add_argument("--platform-cut", type=float, default=0.30)
    p.add_argument("--adjustments", type=float, default=0.0,
                   help="combined VAT/refund/regional-pricing haircut, e.g. 0.15")
    args = p.parse_args(argv)
    if not args.target_net and not args.wishlists:
        p.error("give --target-net and/or --wishlists")

    npc = net_per_copy(args.price, args.discount, args.platform_cut,
                       args.adjustments)
    print("ASSUMPTIONS (re-verify before use): "
          f"price={args.price:.2f} discount={args.discount:.0%} "
          f"platform_cut={args.platform_cut:.0%} "
          f"adjustments={args.adjustments:.0%} "
          f"conversion={args.conversion:.1%}")
    print(f"Net per copy: {npc:.2f}")
    if args.target_net:
        needed = wishlists_needed(args.target_net, args.price,
                                  args.conversion, args.discount,
                                  args.platform_cut, args.adjustments)
        print(f"Wishlists needed for {args.target_net:,.0f} net: {needed:,}")
        print("Sensitivity (conversion -> wishlists needed):")
        for conv in (0.05, 0.075, 0.105, 0.15, 0.20, 0.25):
            n = wishlists_needed(args.target_net, args.price, conv,
                                 args.discount, args.platform_cut,
                                 args.adjustments)
            print(f"  {conv:.1%}: {n:,}")
    if args.wishlists:
        out = expected_outcome(args.wishlists, args.price, args.conversion,
                               args.discount, args.platform_cut,
                               args.adjustments)
        print(f"From {args.wishlists:,.0f} wishlists: "
              f"~{out['expected_sales']:,.0f} sales, "
              f"~{out['expected_net']:,.0f} net in the window")
    print("Estimate only. Conversion benchmarks drift; verify current data.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
