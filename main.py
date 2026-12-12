"""Write one line about the new tenants in the kitchen."""

import os

JOKE = (
    "My smart speaker went quiet when I walked into my own kitchen "
    "— the kettle has been talking about me again."
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
