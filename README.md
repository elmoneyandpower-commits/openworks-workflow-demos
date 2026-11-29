# OpenWorks Sanitized Workflow Demos

Practical, easy-to-audit AI workflows designed for small-business owners who want to save hours each week **without risking customer data leaks or AI math mistakes**.

### Why These Workflows Are Built This Way (In Plain English)
* **Zero Customer Data Exposure:** Built and tested exclusively with realistic fake (synthetic) numbers—never real customer names, logins, or live bank records.
* **No AI Guessing on Math:** Everyday calculators handle the numbers (inventory counts, vendor price jumps, weekly totals) with 100% accuracy. AI is used strictly to organize notes and draft plain-English summaries.
* **Human Approval First:** Nothing is ever emailed, ordered, or paid automatically—the business owner reviews a clean summary and decides what happens next.

---

### What's Inside
* **`demo1_inventory/` (No-Guesswork Inventory & Vendor Check):** Checks supply levels and vendor quotes, flags low stock or sudden price spikes, compares backup suppliers, and includes automated self-checks (`test_stock_watch.py`) plus an example report (`sample_output.md`).
* **`demo2_ops_brief/` (Weekly Operations & Inbox Brief):** Double-checks weekly numbers (`triage_audit.py`), pairs with step-by-step sorting prompts, and produces a clean morning action brief (`sample_output.md`).
* **`ARCHITECTURE_AND_SAFETY.md`:** Plain-English guide covering how we separate math from AI, protect private business data, and run a 15-minute beginner workshop.

### Quick Verification
Run `python3 -m unittest -v` and `python3 stock_watch.py` inside `demo1_inventory`, then run `python3 triage_audit.py` inside `demo2_ops_brief`.
