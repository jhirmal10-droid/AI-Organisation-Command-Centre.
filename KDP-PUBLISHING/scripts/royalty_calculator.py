#!/usr/bin/env python3
"""Estimate Amazon.com paperback royalties using KDP's published US B&W rates.

Always verify the final amount in KDP's live calculator before setting a price.
No network calls, API keys, or paid services are used.
"""
import argparse
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")

def money(value: Decimal) -> str:
    return f"${value.quantize(CENT, rounding=ROUND_HALF_UP)}"

def print_cost(pages: int, trim: str) -> Decimal:
    # Amazon.com, black ink, white/cream paper; regular vs large trim.
    # Large trim includes 8.5 x 11 in.
    if not 24 <= pages <= 828:
        raise ValueError("Paperback page count must be between 24 and 828.")
    if pages <= 110:
        return Decimal("2.30") if trim == "regular" else Decimal("2.84")
    per_page = Decimal("0.012") if trim == "regular" else Decimal("0.0162")
    return Decimal("1.00") + Decimal(pages) * per_page

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pages", type=int, required=True)
    parser.add_argument("--trim", choices=("regular", "large"), default="large")
    parser.add_argument("--price", type=Decimal, required=True)
    parser.add_argument("--print-cost", type=Decimal, help="Override with the exact KDP calculator print cost.")
    args = parser.parse_args()

    cost = args.print_cost if args.print_cost is not None else print_cost(args.pages, args.trim)
    if cost < 0 or args.price <= 0:
        parser.error("Price must be positive and print cost cannot be negative.")

    rate = Decimal("0.60") if args.price >= Decimal("9.99") else Decimal("0.50")
    royalty = (args.price * rate) - cost
    minimum_50 = cost / Decimal("0.50")
    minimum_60 = cost / Decimal("0.60")

    print("Amazon.com paperback estimate (USD)")
    print(f"Pages: {args.pages} | Trim: {args.trim} | Price: {money(args.price)}")
    print(f"Estimated print cost: {money(cost)}")
    print(f"Royalty tier: {int(rate * 100)}%")
    print(f"Estimated royalty per sale: {money(royalty)}")
    print(f"Price threshold for 60% tier: $9.99")
    print(f"Break-even list price at 50% tier: {money(minimum_50)}")
    print(f"Break-even list price at 60% tier: {money(minimum_60)}")
    if royalty <= 0:
        print("WARNING: estimated royalty is zero or negative.")
    print("VERIFY: confirm exact print cost, minimum price, and royalty in KDP's live calculator.")

if __name__ == "__main__":
    main()
