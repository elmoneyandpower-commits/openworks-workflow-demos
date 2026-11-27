import csv
from pathlib import Path

PRICE_SPIKE_PCT = 5.0


def load_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def build_alerts(inventory, quotes, spike_pct=PRICE_SPIKE_PCT):
    quotes_by_sku = {}
    for idx, q in enumerate(quotes, start=2):
        sku = (q.get("sku") or "").strip()
        vendor = (q.get("vendor_name") or "").strip()
        if not sku or not vendor:
            raise ValueError(f"Missing sku or vendor_name in quotes row {idx}")
        try:
            cost = float(q["quoted_unit_cost"])
            lead_days = int(q["lead_time_days"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Invalid numeric field in quotes row {idx} ({sku})") from exc
        if cost < 0 or lead_days < 0:
            raise ValueError(f"Negative cost or lead time in quotes row {idx} ({sku})")
        quotes_by_sku.setdefault(sku, []).append({
            "vendor": vendor,
            "cost": cost,
            "lead_days": lead_days,
        })

    alerts = []
    for idx, item in enumerate(inventory, start=2):
        sku = (item.get("sku") or "").strip()
        name = (item.get("item_name") or "").strip()
        primary = (item.get("primary_vendor") or "").strip()
        if not sku or not name or not primary:
            raise ValueError(f"Missing required text field in inventory row {idx}")
        try:
            on_hand = int(item["on_hand"])
            reorder_pt = int(item["reorder_point"])
            last_cost = float(item["last_unit_cost"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Invalid numeric field in inventory row {idx} ({sku})") from exc
        if on_hand < 0 or reorder_pt < 0 or last_cost < 0:
            raise ValueError(f"Negative inventory values in row {idx} ({sku})")

        sku_quotes = quotes_by_sku.get(sku, [])
        primary_quote = next((q for q in sku_quotes if q["vendor"] == primary), None)
        cheapest_quote = min(sku_quotes, key=lambda x: x["cost"]) if sku_quotes else None

        flags = []
        if on_hand <= reorder_pt:
            flags.append(f"LOW STOCK ({on_hand}/{reorder_pt})")

        if primary_quote and last_cost > 0:
            pct_change = ((primary_quote["cost"] - last_cost) / last_cost) * 100
            if pct_change >= spike_pct:
                flags.append(
                    f"PRICE SPIKE +{pct_change:.1f}% (${last_cost:.2f} -> ${primary_quote['cost']:.2f})"
                )

        alt_note = "Keep primary"
        if cheapest_quote and primary_quote and cheapest_quote["cost"] < primary_quote["cost"]:
            savings = primary_quote["cost"] - cheapest_quote["cost"]
            alt_note = (
                f"Switch to {cheapest_quote['vendor']} "
                f"(${cheapest_quote['cost']:.2f}, save ${savings:.2f}/unit)"
            )

        if flags:
            alerts.append({
                "sku": sku,
                "item": name,
                "flags": " | ".join(flags),
                "recommendation": alt_note,
            })

    return alerts


def format_markdown_table(alerts):
    lines = [
        "| SKU | Item | Alert Flags | Recommended Action (Requires Owner Approval) |",
        "|---|---|---|---|",
    ]
    for a in alerts:
        lines.append(
            f"| {a['sku']} | {a['item']} | {a['flags']} | {a['recommendation']} |"
        )
    return "\n".join(lines)


def run_audit(inv_path, quotes_path):
    inventory = load_csv(inv_path)
    quotes = load_csv(quotes_path)
    alerts = build_alerts(inventory, quotes)
    return format_markdown_table(alerts)


if __name__ == "__main__":
    base = Path(__file__).parent
    print(run_audit(base / "mock_inventory.csv", base / "mock_vendor_quotes.csv"))
