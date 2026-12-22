import os

ENTRY = (
    "Off the heat, toss drained noodles with an egg yolk, grated "
    "Parmesan, cracked black pepper and a splash of starchy water "
    "until each strand turns glossy and clings like carbonara."
)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
        except OSError:
            pass


if __name__ == "__main__":
    main()
