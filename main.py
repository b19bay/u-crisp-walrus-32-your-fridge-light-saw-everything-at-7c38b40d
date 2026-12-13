import os

LINE = "'DANA — WORK LUNCH,' said the tape. 'Just checking,' you lied, fork in her meatloaf. Blame Marcus at breakfast; I'm staying lit till the glow brings Dana in."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
