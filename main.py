"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (at most 160 characters) to entry.txt in the output
directory: three named ingredients and the one trick that makes the
dish taste like fine dining.
"""

import os

# Chocolate chantilly: chocolate and water, whipped over ice, set like
# mousse. Exact quantities and the ice bath are the whole trick.
LINE = (
    "Dark chocolate, water, flaky salt: melt 200g chocolate into 180ml "
    "hot water, whisk over ice till it sets like mousse — truffle-dark, "
    "no cream, no eggs."
)


def output_dir() -> str:
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    out = os.path.abspath(output_dir())
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
