from pathlib import Path

SCENE_DESCRIPTION = (
    "Indonesia is 17,000 islands of volcanoes, temples and surf breaks "
    "where $5 buys a feast, the sunsets stop traffic, and strangers "
    "invite you home for rendang"
)
CALL_TO_ACTION = "book the flight before everyone else does."
ENTRY = " — ".join((SCENE_DESCRIPTION, CALL_TO_ACTION))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
