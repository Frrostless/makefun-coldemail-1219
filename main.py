"""Cold-email subject formula entry, final set v4: yesterday's number."""

import os

ENTRY = """Formula: "[Name]: [number] [customers] hit [problem] yesterday"
Example: "Maya: 44 shoppers hit Northwind's payment error yesterday" """


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
