from pathlib import Path

TEXT = (
    "DECLINED, 2:09 a.m.: $77.77 at CrystalBarn for a 'money manifestation "
    "crystal.' Balance: $5.55. I'm your checking account — I manifested "
    "this text, not rent."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
