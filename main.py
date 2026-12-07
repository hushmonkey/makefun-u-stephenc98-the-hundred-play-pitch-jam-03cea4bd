#!/usr/bin/env python3
import os
# v1 draft: debt-collector landlord was funny but borrowed existing games
# v2 draft: weather app that fights you - clear, but replay reason was generic levels
# v3 pitch: debtor you outbid with furniture, debt changes who bids, floors rotate
# v4 tweak: cut flavor words, keep first 30s vivid, stay under 800 chars / 120 words
NAME = "Eviction Notice: You Owe the Moon"
HOOK = "You buy the debtors' furniture at auction to stop their landlord from repossessing the moon."
LOOP = "In 30 seconds: a gavel falls, furniture flies past, you bid with coins you steal from other bidders, then drag a sofa onto the moon to hide it."
WHY = "Each run the debt rotates to a new tenant, the auctioneer secretly marks one lot as cursed, and your stolen-coin tricks unlock different moon hideouts that change who chases you next run."
ENTRY = f"{NAME}\n{HOOK}\n{LOOP}\n{WHY}"
WORDS = len(ENTRY.split())
assert 1 <= len(ENTRY) <= 800, len(ENTRY)
assert WORDS <= 120, WORDS
assert ENTRY.count("\n") == 3
assert all(line.strip() for line in ENTRY.splitlines())
try:
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w", encoding="utf-8").write(ENTRY + "\n")
except PermissionError:
    open("/tmp/entry.txt", "w", encoding="utf-8").write(ENTRY + "\n")
print(ENTRY)
print(f"# chars={len(ENTRY)} words={WORDS}")
