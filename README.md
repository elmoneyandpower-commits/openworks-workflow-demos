# OpenWorks Sanitized Workflow Demos

Self-contained small-business workflow prototypes built with synthetic data, fail-loud validation, and human-in-the-loop approval before any external message is sent or order/payment is executed.

## Structure
- `demo1_inventory/`: Validates inventory and vendor quote CSVs, flags low stock and price spikes, compares backup vendors, includes unit tests (`test_stock_watch.py`), and provides `sample_output.md`.
- `demo2_ops_brief/`: Runs deterministic numeric checks (`triage_audit.py`) on sample weekly items, pairs with structured triage prompts, and provides `sample_output.md`.
- `ARCHITECTURE_AND_SAFETY.md`: Covers deterministic-vs.-AI division of labor, data/safety guardrails, and the 15-minute community session plan.

## Quick Verification
Run `python3 -m unittest -v` and `python3 stock_watch.py` inside `demo1_inventory`, then run `python3 triage_audit.py` inside `demo2_ops_brief`.
