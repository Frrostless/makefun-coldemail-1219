"""Cold-email subject formula entry, final set v3: found-three list."""

import os

ENTRY = """Formula: "[Name], I found 3 [problems] on [page] — want the list?"
Example: "Maya, I found 3 checkout errors on Northwind's payment page — want the list?" """


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
