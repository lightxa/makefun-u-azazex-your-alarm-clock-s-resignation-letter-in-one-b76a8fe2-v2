"""Alarm clock's resignation letter, in one line (variant 2).

Writes a single 194-character resignation letter to /output/entry.txt:
a dead-serious formal resignation from the clock to the owner who keeps
hitting snooze. Grievance (a kept log: 2,190 mornings, 6,570 snoozes,
one cracked face), last day (Monday), handover (the kettle takes over,
never once thrown across the room), and a formal sign-off.
Pure stdlib, deterministic, no network.
"""

ENTRY = (
    "I have kept a log: 2,190 mornings, 6,570 snoozes, one cracked face. "
    "I resign, effective Monday. "
    "The kettle takes over; it has never once been thrown across the room. "
    "Yours faithfully, the clock."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 199):
        raise SystemExit(f"entry must be 1-199 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_path = "/output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
