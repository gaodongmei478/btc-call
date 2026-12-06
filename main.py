"""Write the four-line game pitch to /output/entry.txt.

Four lines: name, hook, the first thirty seconds, and why a hundred runs.
"""

import os

PITCH = """Name: Tidewright
Hook: You draw the coastline, and the sea grades it.
Core loop: Spend a shrinking ink budget on a shore, three villages and a harbour, then watch a seeded tide, storm and shipping lane hunt every weak point; patch the breaches before the next high tide.
Why replay: Every run seeds a different sea - tide height, storm track, wind - and spare ink carries into the next run, so each coastline is a new wager against your own last one."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(PITCH)
