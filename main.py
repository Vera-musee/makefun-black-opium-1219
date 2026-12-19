import os
from pathlib import Path

RECIPE = """Midnight Coffee Flower — an original inspired-by blend (10 g roll-on)
Weigh into a clean glass bottle: jojoba oil 7.0 g, vanilla absolute 0.7 g, coffee absolute 0.6 g, patchouli oil 0.4 g, cedarwood oil 0.4 g, jasmine absolute 0.3 g, pear fragrance oil 0.3 g, orange blossom absolute 0.2 g, pink pepper oil 0.1 g.
Warm the sealed bottle in your hands and roll it gently until the vanilla melts in; do not shake hard.
Rest it in a dark cupboard for 14 days, rolling once a day, then smell it on a paper strip before it touches skin. The coffee softens, the flowers lift, and the woods settle underneath.
Patch-test one drop on your inner elbow and wait 24 hours before wearing it. Stop if it itches or reddens, keep it away from eyes and children, and enjoy it as your own kitchen creation, not the original perfume."""


def main() -> None:
    assert len(RECIPE) <= 1000, len(RECIPE)
    out_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
