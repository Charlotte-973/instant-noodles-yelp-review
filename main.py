import os

LINE = "★★☆☆☆ 2:13am, I'm packet three this week, eaten from Tuesday's unwashed mug — you obeyed my 'boil 3 minutes' to the second. The essay due at nine wishes you read it that closely."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
