#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook.

Writes one short playbook to /output/entry.txt: how a solo developer
with $0 upfront capital and an AI coding assistant earns a first $500
in 72 hours, selling missed-call booking pages to repair shops.
"""

import os

PLAYBOOK = (
    "72 HOURS, $0 UPFRONT: SELL MISSED-CALL BOOKING PAGES TO REPAIR SHOPS.\n"
    "H0-2: With your AI assistant, build ONE one-page booking form (name, phone, "
    "service, time) that sends each booking to the owner's WhatsApp. Test it on "
    "your own number.\n"
    "H2-6: On Google Maps list 60 independent repair shops in your city that show "
    "a phone number but no online booking. WhatsApp each owner: 'Hi [Name], I'm "
    "[You]. Customers who can't book online call once, get no answer, and drive "
    "elsewhere. I build a one-page booking form that sends bookings straight to "
    "your WhatsApp, live in 2 hours, $25 once, paid only after it's live. Want a "
    "demo link for your shop?'\n"
    "H6-24: Deliver 5 at $25 = $125. Clone the template, change shop name and "
    "services, send a test booking, then a Stripe Payment Link. Paid on delivery.\n"
    "H24-48: Deliver 8 more at $25 = $200 (total $325). Ask each buyer for the "
    "name of one other shop owner.\n"
    "H48-72: Deliver the last 7 at $25 = $175. TOTAL: 20 x $25 = $500. "
    "60 messages, 1 in 3 says yes."
)


def main() -> None:
    # The gate accepts 1 to 1000 characters of UTF-8 text; fail loudly
    # here instead of shipping an entry the gate would refuse.
    assert 1 <= len(PLAYBOOK) <= 1000, len(PLAYBOOK)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)


if __name__ == "__main__":
    main()
