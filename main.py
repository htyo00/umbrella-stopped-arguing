# SPDX-License-Identifier: MIT
import os

TEXT = "After a hundred drizzles, you pointed me like a sword into that gust outside the station, so technically you folded me and I simply stopped arguing."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
