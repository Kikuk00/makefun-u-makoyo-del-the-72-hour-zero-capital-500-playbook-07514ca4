#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook: writes the playbook text to /output/entry.txt.

Standard library only. Deterministic: the text is fixed.

Playbook design (win-first, from winner-analysis.md):
- Specificity over length: every step names a real platform (Upwork / Fiverr /
  X DMs), a named buyer type with a concrete pain, an exact deliverable, an
  exact price, and a verbatim outreach message sendable today.
- Sums add up: $125 x2 = $250, $75 x2 = $150, $100 x1 = $100, total $500.
- Timeline adds up: hours 0-12, 12-36, 36-72 = 72 hours, $0 upfront, paid
  on completion. No blog, audience, learn-to-code or job advice.
- Original: different buyers, platforms and prices from the sibling
  $1,000 playbook (local trades via Google Maps); nothing copied from it.
"""

import os

# The playbook as named paragraph parts, joined in order. Splitting it this
# way keeps each step readable and editable on its own; the joining below
# reproduces the original text exactly, byte for byte.
PARTS = [
    "$0 upfront, 72 hours, $500. Solo dev, free AI assistant, paid on completion.",
    "1. HOURS 0-12, Upwork: pitch 20 slow Shopify stores (over 5s load); slow checkout bleeds sales. Do: lazy-load images, remove dead apps. $125 x2 = $250. Send: \"Hi Sara, your store loads in 6.1s and loses checkouts. I cut it under 3s in 24h for $125, paid only on proof. Reply YES.\"",
    "2. HOURS 12-36, Fiverr: pitch 30 Etsy sellers with no email list; every visitor who leaves is gone for good. Do: one-page capture page in 2h. $75 x2 = $150. Send: \"Hi Mia, your shop collects zero emails. I build your capture page in 2h for $75, paid only after 10 signups. Reply YES.\"",
    "3. HOURS 36-72, X DMs: pitch 30 SaaS founders whose welcome emails hit spam; trials never activate. Do: fix SPF/DKIM, rewrite welcome email. $100 x1 = $100. Send: \"Hi Tom, your welcome emails land in spam so trials never activate. I fix it today for $100, paid only when a trial activates. Reply YES.\"",
    "Total $250+$150+$100 = $500 in 72h. Start step 1 now.",
]

# Joining: a blank line after the opening line, then the steps separated by
# single newlines - this reproduces the original text exactly, byte for byte.
TEXT = PARTS[0] + "\n\n" + "\n".join(PARTS[1:])


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
