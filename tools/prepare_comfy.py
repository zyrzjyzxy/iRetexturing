"""Stage clean inputs for a local ComfyUI install without touching existing jobs."""
import argparse
import csv
from pathlib import Path
from shutil import copyfile

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--comfy-root", type=Path, required=True, help="ComfyUI root folder")
    parser.add_argument("--seam", type=Path, default=EXAMPLES / "seam.png",
                        help="optional override for the bundled seam mask")
    args = parser.parse_args()
    dest = args.comfy_root.resolve() / "input" / "iretexturing"
    if not dest.parent.is_dir() or dest.exists():
        parser.error("Expected an existing input/ and no existing input/iretexturing/.")
    with Image.open(args.seam) as mask:
        if mask.format != "PNG" or "A" not in mask.getbands():
            parser.error("Supply a PNG with an alpha channel.")
        low, high = mask.getchannel("A").getextrema()
        if low == high:
            parser.error("The seam mask must have varying alpha values.")
    with (EXAMPLES / "samples.csv").open(encoding="utf-8", newline="") as stream:
        paths = [r[k] for r in csv.DictReader(stream) for k in ("original", "mask", "texture")]
    pairs = EXAMPLES / "transfer/pairs.csv"
    if pairs.exists():
        with pairs.open(encoding="utf-8", newline="") as stream:
            paths.extend("transfer/" + r[k] for r in csv.DictReader(stream) for k in ("item", "texture"))
    for rel in paths:
        path = (EXAMPLES / rel).resolve()
        if not path.is_relative_to(EXAMPLES) or not path.is_file() or not (dest / rel).resolve().is_relative_to(dest):
            raise ValueError(rel)
    dest.mkdir()
    for rel in sorted(set(paths)):
        (dest / rel).parent.mkdir(parents=True, exist_ok=True)
        copyfile(EXAMPLES / rel, dest / rel)
    copyfile(args.seam, dest / "seam.png")
    print("Staged inputs in", dest)


if __name__ == "__main__":
    main()
