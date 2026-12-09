from pathlib import Path

SENTENCE = (
    "Turn every daily check-in into a collectible badge stamp and let seven "
    "stamps mint a shareable streak badge, so returning daily visibly builds "
    "toward a reward worth showing friends."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
