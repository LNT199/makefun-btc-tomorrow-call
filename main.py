"""BTC Tomorrow call — writes the entry text to the output directory."""

import os

ENTRY = "Tomorrow BTC squeezes from $47,500 to $50,000: the 25bp hike is 99% priced in, so the 19:00 UTC FOMC dot plot is the only surprise, and a balanced 2027 dot lets Dec 7's $214M of ETF inflows — back after $1.8B of outflows and a $3.6B liquidation flush — press thin books higher. Dead on any 1-hour close below $46,100."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
