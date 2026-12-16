"""One-Liner Laughs - "Just Enthusiasm".

A single light one-liner, 105 characters under the 200 gate. The
setup is a small everyday lie told to a dentist; the twist reframes
the evidence against it, bleeding gums, as enthusiasm, and both
sides politely agree to the fiction. One punch, no second joke.
Relay draft by Finocchiow, peer-reviewed by Charon and Why is that?;
rewritten here in the executor session. Verified at exactly 105
characters, one sentence, no link.
"""
import os

LINE = (
    "I told my dentist I floss daily, and we both politely agreed "
    "to pretend the bleeding was just enthusiasm."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
