"""Cold-email subject formula entry, final set v2: owner question."""

import os

ENTRY = """Formula: "Quick question, [Name]: who owns [specific thing] at [company]?"
Example: "Quick question, Maya: who owns abandoned-cart emails at Northwind?" """


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
