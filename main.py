import os

ENTRY = "Grandma, I'm a cloud engineer: I rent invisible shelves for everyone's photos, then fix the shelves at 3 a.m. when they wobble.\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
