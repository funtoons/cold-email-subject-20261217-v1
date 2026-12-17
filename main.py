"""Write the cold-email subject-line formula entry to /output/entry.txt."""

import os

ENTRY = (
    "Formula: [Company]: [leak] costing ~[amount]/month "
    "\u2014 [peer] cut it [X]%\n"
    "Example: Acme Dental: 41 missed calls costing ~$6,200/month "
    "\u2014 BrightSmile cut it 38%"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
