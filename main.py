from pathlib import Path

# The typo outlived the budget; my key did not.

MESSAGE = (
    "Sorry: overnight I retried one typo 40,000 times, "
    "burned the month's API budget; typo lives. I've revoked my key."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
