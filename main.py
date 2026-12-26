"""A complete, memorable bowl of ramen, cookable from one sentence."""

from pathlib import Path

LINE = (
    "Simmer pork bones, ginger and garlic 3 hours, season with soy, "
    "mirin and sesame oil, cook fresh noodles 90 seconds, top with a "
    "jammy egg, chashu and scallions, and finish with chili oil."
)
GATE = 200


def main():
    if not 1 <= len(LINE) <= GATE:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1..{GATE}")
    for spot in (Path("/output"), Path(__file__).resolve().parent / "output"):
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({len(LINE)} chars): {LINE}")
        return
    raise SystemExit("no folder would accept the entry")


if __name__ == "__main__":
    main()
