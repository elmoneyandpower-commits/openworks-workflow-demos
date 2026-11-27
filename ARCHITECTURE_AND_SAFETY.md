# Architecture, Safety Guardrails & Community Session Plan

## 1. Deterministic Code vs. AI Synthesis
- **Deterministic checks first:** `stock_watch.py` and `triage_audit.py` validate inputs, reject negative or malformed numbers loudly, compare prices/thresholds, and check invoice totals without relying on AI arithmetic.
- **AI for drafting & structuring:** Language workflows turn structured findings into plain-English summaries, priority views, and draft messages for human review.

## 2. Data & Safety Boundaries
- **Synthetic data only:** All names, emails, addresses, phone numbers, SKUs, and invoices in this repo are fictional placeholders.
- **Zero credentials or private data:** Never paste passwords, banking/payment details, API keys, or sensitive client, health, legal, or employee records into prompts or public demos.
- **Mandatory human-in-the-loop:** No supplier order, customer reply, or invoice payment is executed automatically; external actions remain drafts or flags until a human approves.

## 3. 15-Minute Plain-English Community Session Outline
- **0:00–3:00 (Plain-English Frame):** Explain AI as a fast sorter and rough-draft helper while the business owner stays in charge of approvals, money, and customer commitments.
- **3:00–8:00 (Sanitized Walkthrough):** Walk step by step through a realistic fake example (low stock + vendor price jump, or urgent inbox items + a duplicate invoice charge).
- **8:00–12:00 (Safety & Verification Rules):** Cover what never goes into prompts (logins, private customer/payment data) and how to spot math or context mistakes before acting.
- **12:00–15:00 (One-Task Takeaway):** Have each participant choose one low-risk weekly task to test with human sign-off.
