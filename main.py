from pathlib import Path

ENTRY = (
    "Office party, his wife asked how we met, with him beside her. "
    '"At the hotel— office. Sorry, the office."'
)


def main() -> None:
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        local = Path("output/entry.txt")
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
