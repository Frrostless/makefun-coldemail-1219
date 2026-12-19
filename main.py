"""Cold-email subject formula entry, final set v1: teardown offer."""

import os

ENTRY = """Formula: "12-min teardown of [company]'s [page], [Name]?"
Example: "12-min teardown of Northwind's checkout page, Maya?" """


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
