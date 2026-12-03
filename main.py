import os
import sys

FORECAST = (
    "BTC closes 6 Dec at $54,000. Today's flush to $50,855 on the NSA quantum "
    "warning bounced to $52,800 on 3x normal volume: capitulation, not a slow "
    "bleed. Buyers defend the $52,800 realized-price line; a close under "
    "$50,800 breaks it and opens $48,000."
)


def main():
    text = FORECAST
    if not (1 <= len(text) <= 280) or not text.strip():
        print("gate failed: entry must be 1-280 chars, got %d" % len(text),
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print("chars: %d" % len(text))
    return 0


if __name__ == "__main__":
    sys.exit(main())
