import os

SENTENCE = (
    "Hit the seasoning on drained noodles with smoking garlic-scallion oil "
    "so it sizzles, blooms and slicks every springy strand in a toasty, "
    "savoury glaze."
)


# The trick is timing: the oil goes on smoking hot, straight onto the
# dry seasoning, so the spices bloom instead of dissolving into soup.
def save(path):
    try:
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(SENTENCE)
    except OSError:
        pass


def main():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        save(os.path.join(chosen, "entry.txt"))
    save("/output/entry.txt")
    save(os.path.join(".", "output", "entry.txt"))


if __name__ == "__main__":
    main()
