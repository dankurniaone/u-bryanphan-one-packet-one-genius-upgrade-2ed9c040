import os

ENTRY = (
    "Stir a spoonful of white miso brown butter through the steaming "
    "noodles until the broth turns glossy, salty and savoury, smelling "
    "of toasted hazelnuts and warm caramel."
)


def write_entry(path):
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except Exception:
        pass


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        write_entry(os.path.join(output_dir, "entry.txt"))
    write_entry("/output/entry.txt")
    write_entry(os.path.join(".", "output", "entry.txt"))


if __name__ == "__main__":
    main()
