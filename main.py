import os

# One line, <= 199 chars: the brutally honest restart popup, timed for the worst moment.
ENTRY = "Restart required to install updates. We waited until you had 40 tabs open, zero saved, and one deadline left \u2014 that's what we call perfect timing."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
