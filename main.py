"""Write the four-line game pitch to /output/entry.txt.

Four lines: name, hook, the first thirty seconds (tension in real time), and
why a hundred runs still surprise.
"""

import os

PITCH = """Name: Tidewright
Hook: You draw the coastline, and the sea tests it.
Core loop: With a shrinking ink budget, draw a shore, three villages and a harbour; then survive a seeded tide that erodes your ink line in real time while you patch breaches before the water reaches the doors.
Why replay: Each run seeds a new sea - tide height, storm track and wind - and the ink you save is carried into the next run, so every coast is a wager against your own last one and the hundredth run is a tighter line."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(PITCH)
