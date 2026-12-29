# SPDX-License-Identifier: MIT
import os

# Revision: six-dollar gas-station umbrella; the punchline is the fine print.
TEXT = (
    "I cost six dollars at a gas station, so you didn't buy storm insurance, "
    "you bought a suggestion, and the gust outside your interview just read the fine print."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
