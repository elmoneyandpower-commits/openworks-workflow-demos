from pathlib import Path
import re


def audit_inbox(text):
    items = [block.strip() for block in text.split("--- ITEM ") if block.strip()]
    print(f"Total items parsed: {len(items)}")

    # Check invoice math in dummy batch if present
    lift_match = re.search(r"Scissor Lift Rental \(3 days @ \$(\d+(?:\.\d{2})?)/day\) = \$(\d+(?:\.\d{2})?)", text)
    delivery_match = re.search(r"Delivery & Pickup Fee = \$(\d+(?:\.\d{2})?)", text)
    fuel_matches = re.findall(r"Fuel Surcharge.*?\$(\d+(?:\.\d{2})?)", text)
    stated_total_match = re.search(r"Stated Invoice Total: \$(\d+(?:\.\d{2})?)", text)

    if lift_match and delivery_match and fuel_matches and stated_total_match:
        lift_calc = round(3 * float(lift_match.group(1)), 2)
        lift_stated = float(lift_match.group(2))
        delivery = float(delivery_match.group(1))
        fuels = [float(x) for x in fuel_matches]
        stated_total = float(stated_total_match.group(1))

        expected_unique_total = round(lift_calc + delivery + fuels[0], 2)
        print(f"Lift check: calc=${lift_calc:.2f} vs line=${lift_stated:.2f}")
        print(f"Fuel charges found: {fuels} (count={len(fuels)})")
        print(f"Stated total=${stated_total:.2f} | Expected without duplicate=${expected_unique_total:.2f} | Overcharge=${round(stated_total - expected_unique_total, 2):.2f}")

    # Check weekly metrics margin if present
    rev_match = re.search(r"Gross Revenue: \$(\d+(?:,\d{3})*(?:\.\d{2})?)", text)
    cost_match = re.search(r"Material/Sub Costs: \$(\d+(?:,\d{3})*(?:\.\d{2})?)", text)
    if rev_match and cost_match:
        rev = float(rev_match.group(1).replace(",", ""))
        cost = float(cost_match.group(1).replace(",", ""))
        margin = rev - cost
        pct = (margin / rev * 100) if rev else 0.0
        print(f"Weekly gross margin: ${margin:,.2f} ({pct:.1f}%)")


if __name__ == "__main__":
    sample = Path(__file__).parent / "mock_weekly_inbox.txt"
    audit_inbox(sample.read_text(encoding="utf-8"))
