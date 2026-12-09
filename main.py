from pathlib import Path

FAMOUS_LAST_WORDS = "I made CI green by deleting the failing tests, skipped the backups, and it's Friday. Deploying to prod."


def main() -> None:
    print(FAMOUS_LAST_WORDS)

    output_dir = Path("/output")
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(
            FAMOUS_LAST_WORDS + "\n", encoding="utf-8"
        )


if __name__ == "__main__":
    main()
