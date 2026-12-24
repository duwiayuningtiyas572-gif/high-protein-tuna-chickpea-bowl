import os
from pathlib import Path

ENTRY = (
    "Half-mash 100g chickpeas with 80g Greek yogurt, 1 tsp mustard, "
    "2 tsp lemon + 1 tsp pickle brine; fold in 120g drained tuna, "
    "chopped pickle, cucumber + hot sauce: 40g protein."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180 or "\n" in ENTRY:
        raise ValueError("entry must be one line of at most 180 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    tmp = output_dir / "entry.txt.tmp"
    tmp.write_text(ENTRY, encoding="utf-8")
    tmp.replace(output_dir / "entry.txt")


if __name__ == "__main__":
    main()
