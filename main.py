import os

ENTRY = (
    "Update: five-minute fix complete, three days later! "
    "I changed one line, then every line that trusted it, "
    "then the ones that had only heard rumors \u2014 all green, "
    "and I've named the rewrite 'v2' so it sounds intentional."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
