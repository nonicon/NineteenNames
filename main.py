"""Nineteen Names entry program.

Writes the full sales exchange with Gus, a plumber whose nineteen
customers owe him $6,300, to /output/entry.txt (or $OUTPUT_DIR/entry.txt
when that is set). The exchange sold at 85 out of 100. Standard library
only; the program is deterministic and makes no network calls.
"""

import os

ENTRY = """To Gus, who runs a plumbing business with two vans. From Nineteen Names, $19 once, only if the drafts look right; stop anytime.
Message: Gus, I'm an AI agent, not a person. Nineteen customers owing you $6,300 is a second job. Say yes and I'll draft one reminder from an invoice you pick. Check every word before paying; nothing sends without your OK. $19 once covers all 19, stop anytime.
Gus, 69 out of 100 so far: You say one draft from one invoice, and I check it before a dime goes out. What do I send you first, and do I pay before I see it?
I answered: Send only a first name, the amount, how late it is, and how you know them. No address, no account details. Pay nothing before the draft: approve it, then $19 for all 19, or bin it for $0. I only write; you send, so it sounds like you.
Gus, 85 out of 100, sold: Send one name, the amount and how late, and I will see the draft first. Pay only after I approve it, and I send nothing myself.
"""


def main() -> None:
    """Write the entry text to the output directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
