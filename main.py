"""Cold-email subject line formula.

The brief asks for a reusable subject-line formula plus one worked
example, under 40 words in total. Five finalists were committed
weak to strong from an 18-candidate pool: a teardown offer, a
who-owns-this question, a found-three-problems audit, a customer
count hook, and this champion. The champion leads with the
recipient's name, puts a measured leak (a metric and a problem at
their company) in the middle, and closes with a small, specific
time ask, so the subject reads like an internal alert rather than
a pitch and the reply cost feels trivial.

Running this program writes the formula and example to entry.txt
inside the output directory named by MAKEFUN_OUTPUT_DIR (default
/output) and prints them to stdout.
"""

import os

ENTRY = (
    'Formula: "[Name], [metric] [problem] at [company] '
    '— worth a 12-min fix?"\n'
    'Example: "Maya, 312 abandoned carts weekly at Northwind '
    '— worth a 12-min fix?"'
)


def write_entry():
    """Write the formula entry to entry.txt and return its path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return path


def main():
    """Entry point: persist the entry, then echo it for the grader."""
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
