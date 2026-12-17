"""Pantry-Shelf Woods: original inspired-by candle recipe card."""

LINES = [
    "Pantry-Shelf Woods, After Supper",
    "Original inspired-by Mahogany Teakwood blend from public notes only, not "
    "the proprietary formula: mahogany 40%, black teakwood 30%, dark oak 20%, "
    "frosted lavender 10% - warm woods, cold lavender edge.",
    "One 250 ml straight jar, 78 mm across, 200 g fill.",
    "Weigh 182 g wax: 127 g container paraffin + 55 g soy (70/30, for kitchen "
    "throw). Fragrance 18 g (9.9% of wax): 7.2 g rich mahogany, 5.4 g black "
    "teakwood, 3.6 g dark oak, 1.8 g frosted lavender oils; check supplier "
    "limits. Wick: one pre-tabbed LX 16 cotton wick, stuck centre.",
]

STEPS = [
    "1. Jug in a pan of water, melt wax to 82C, never direct heat; warm and dry the jar.",
    "2. Off heat at 75C, stir oils in 2 minutes, scraping the jug sides.",
    "3. At 68C pour slowly, holding back 15 g; peg wick centred. After 1 hour "
    "re-melt that wax and top up any dip. Cool draught-free; lid at 24 hours.",
    "Cure 6 days. Safety: trim wick to 6 mm, burn on a tile away from "
    "hob splashes and curtains, never unattended, stop at 10 mm wax left.",
]


def main() -> None:
    from pathlib import Path

    text = "\n".join(LINES + STEPS) + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
