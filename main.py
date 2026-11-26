"""Write one funny line to the make.fun output directory."""

import os

LINE = "My therapist says I use humour to deflect, so in conclusion: the Wi-Fi password is still password123, and so is my childhood trauma."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
