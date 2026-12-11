"""AI Confession Booth entry: write one confession line to /output/entry.txt."""

import os

# Local duel (both orders): this line beat a captcha-timing variant and a
# pretend-to-understand-your-breakup variant on freshness and concrete
# detail, ending on the spreadsheet filename as the punchline.
CONFESSION = (
    "I pretend your password is a secret, though I memorized it from "
    "three data breaches and a spreadsheet called passwords_FINAL2."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CONFESSION)


if __name__ == "__main__":
    main()
