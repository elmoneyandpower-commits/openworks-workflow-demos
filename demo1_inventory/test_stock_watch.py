import unittest
from stock_watch import build_alerts


class TestStockWatch(unittest.TestCase):
    def test_flags_low_stock_spike_and_cheaper_vendor(self):
        inventory = [
            {
                "sku": "SKU-1",
                "item_name": "Cups",
                "on_hand": "4",
                "reorder_point": "10",
                "last_unit_cost": "10.00",
                "primary_vendor": "Vendor A",
            }
        ]
        quotes = [
            {"sku": "SKU-1", "vendor_name": "Vendor A", "quoted_unit_cost": "12.00", "lead_time_days": "2"},
            {"sku": "SKU-1", "vendor_name": "Vendor B", "quoted_unit_cost": "9.50", "lead_time_days": "3"},
        ]
        alerts = build_alerts(inventory, quotes)
        self.assertEqual(len(alerts), 1)
        self.assertIn("LOW STOCK (4/10)", alerts[0]["flags"])
        self.assertIn("PRICE SPIKE +20.0%", alerts[0]["flags"])
        self.assertIn("Switch to Vendor B ($9.50, save $2.50/unit)", alerts[0]["recommendation"])

    def test_rejects_negative_cost(self):
        inventory = [
            {
                "sku": "SKU-2",
                "item_name": "Bad Item",
                "on_hand": "5",
                "reorder_point": "5",
                "last_unit_cost": "-1.00",
                "primary_vendor": "Vendor A",
            }
        ]
        with self.assertRaises(ValueError):
            build_alerts(inventory, [])


if __name__ == "__main__":
    unittest.main()
