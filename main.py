import os

ENTRY = "Dana, it's 2 a.m.; you ate the last slice at midnight, so stop opening me every ten minutes like a new $18 pizza will apologize and appear."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
        handle.write("\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
