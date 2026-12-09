import os

PLAN = (
    "Day 1: the agent finds 40 local clinics with messy inboxes on Google Maps and drafts a 2-line pitch: "
    "AI inbox triage plus reply drafts for $260 flat. You send 40 emails. Days 2-3: the agent books 8 calls, "
    "you close 4 clients at $260 = $1,040. Days 4-6: the agent drafts every reply in Gmail, you approve and send; "
    "each client takes about 2 hours. Day 7: invoice on Stripe, paid the same day. Cost to start: $0 - free Gmail, "
    "free agent, Stripe takes 2.9% (about $30), so 4 x $260 nets just over $1,000 after fees. Expect 30 emails ignored and 2 no-shows; "
    "the 40-outreach math still closes 4. First action today: list 10 clinics near you and let the agent draft the pitch."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(PLAN)
