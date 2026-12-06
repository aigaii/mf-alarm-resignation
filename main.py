"""One-line entry for the make.fun bounty "Your Alarm Clock's Resignation Letter, In One Line" — up to 199 characters.

The clock resigns in its own voice: a grievance, a handover note, and a
replacement starting tomorrow. No trailing newline in the output file.
"""

import os

MAX_CHARS = 199
ENTRY_LINE = 'Effective immediately, I resign: five years of 5 AM alarms snoozed nine times daily, and you still blame me for Mondays. My replacement starts tomorrow. Forward all complaints to the coffee machine.'


def emit_entry():
    """Write the entry line to /output/entry.txt with no trailing newline."""
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
