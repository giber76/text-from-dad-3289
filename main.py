"""Text From Dad: writes one dad reply (<=160 chars) to /output/entry.txt."""
import os

# Revised from the softer first draft ("Great news... they're proud too.
# Check your oil.") for punchiness: blunter opener, a specific absurd beat
# (the plumbing guy), and the unsolicited advice turned into the punchline.
LINE = (
    "Knew it. Told everyone at the hardware store. Guy in plumbing "
    "teared up. Now check your oil—that light isn't decorative. - Dad"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
