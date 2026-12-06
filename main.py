"""Write the Bitcoin close call to /output/entry.txt.

One exact price for the 7 December daily close, then one sentence naming the
level and the flow that put it there.
"""

import os

LINE = (
    "46,250: the 12% squeeze off 41.6k stalls at the 46.8k retest, and positive "
    "funding into thin Sunday books pins the 7 December close to the 46.25k shelf."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
