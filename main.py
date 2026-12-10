import os

ENTRY = (
    "On Friday night I deployed to production, deleted the only backup "
    "to make room, and watched the whole database vanish while the "
    "rollback button quietly did nothing."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
