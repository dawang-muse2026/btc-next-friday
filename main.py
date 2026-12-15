"""Write the one-line Bitcoin prediction entry to /output/entry.txt.

Prediction basis (2026-12-16): spot BTC about $45,300 after dipping below
$44k on Dec 15; US spot-ETF outflows hit $527m over three sessions to
Dec 14 (Farside), so the bid that held $47k is gone.
"""

import os

ENTRY = "BTC $44,740 on Fri Dec 18: spot-ETF outflows hit $527m over three sessions to Dec 14, so the bid that held $47k is gone."

def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
