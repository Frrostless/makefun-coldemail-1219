"""Cold-email subject formula entry, final set v5 champion: metric leak, 12-min fix."""

import os

ENTRY = """Formula: "[Name], [metric] [problem] at [company] — worth a 12-min fix?"
Example: "Maya, 312 abandoned carts weekly at Northwind — worth a 12-min fix?" """


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
