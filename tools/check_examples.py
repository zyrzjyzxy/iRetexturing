"""Validate sample pairing and exported ComfyUI graph links offline."""
import csv
import hashlib
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "examples"


def rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def inspect(path):
    with Image.open(path) as im:
        size = im.size
        im.verify()
    return size


def check_metadata():
    # Load all PNG chunks, including text stored after the image data.
    markers = ("workflow", "prompt", "comfyui", "class_type", "sampler_name")
    for path in BASE.rglob("*"):
        if not path.is_file() or path.name.startswith("."):
            continue
        if path.suffix.lower() not in {".png", ".jpg", ".jpeg"}:
            continue
        with Image.open(path) as im:
            im.load()
            fields = dict(im.info)
            if im.format == "PNG":
                fields.update(im.text)
            if im.format == "JPEG":
                fields.update({f"segment{i}": v for i, (_, v) in enumerate(im.applist)})
            for key, value in fields.items():
                if key == "icc_profile":
                    continue
                text = f"{key} {value}".casefold()
                check(not any(m in text for m in markers), f"Workflow metadata in {path.name}")


def main():
    check_metadata()
    samples = rows(BASE / "samples.csv")
    ids = {r["sample_id"] for r in samples}
    check(len(ids) == len(samples) > 0, "IDs must be present and unique")
    for r in samples:
        sizes = {}
        for key in ("original", "mask", "texture", "output"):
            f = BASE / r[key]
            check(f.stem == r["sample_id"] and f.parent == BASE / key, f)
            sizes[key] = inspect(f)
        check(sizes["original"] == sizes["mask"] and sizes["texture"] == (256, 256), r)
    pairs = BASE / "transfer/pairs.csv"
    transfer = rows(pairs) if pairs.is_file() else []
    for r in transfer:
        for key in ("item", "texture", "output"):
            inspect(pairs.parent / r[key])
    graphs = sorted(p for p in (ROOT / "workflows").glob("*.json") if not p.name.startswith("."))
    check({"inference.json", "batch_inference.json"} <= {p.name for p in graphs}, "Missing workflows")
    expected = "de068989f86688fd6c0df685f9341fdd32e41ab67acc304bfb95aa246cad44d7"
    check(hashlib.sha256((BASE / "seam.png").read_bytes()).hexdigest() == expected,
          "Bundled mask differs from the verified release copy")
    with Image.open(BASE / "seam.png") as seam:
        check(seam.format == "PNG" and "A" in seam.getbands(), "Expected an alpha mask")
        low, high = seam.getchannel("A").getextrema()
        check(low < high, "Empty or constant seam mask")
        print(f"Seam mask: {seam.width} x {seam.height}, alpha range {low}..{high}")
    for f in graphs:
        w = json.loads(f.read_text(encoding="utf-8"))
        nodes = {n["id"]: n for n in w["nodes"]}
        links = {link[0]: link for link in w["links"]}
        check(len(nodes) == len(w["nodes"]) and len(links) == len(w["links"]), f)
        check(nodes[290]["type"] == "LoadImageMask" and
              nodes[290]["widgets_values"][:2] == ["iretexturing/seam.png", "alpha"],
              f"Unexpected seam input in {f.name}")
        for link in links.values():
            check(link[1] in nodes and link[3] in nodes, link)
        for node in nodes.values():
            for entry in node.get("inputs", []):
                if entry.get("link") is not None:
                    check(entry["link"] in links and links[entry["link"]][3] == node["id"], entry)
            if node["type"] == "LoadImage":
                inspect(BASE / node["widgets_values"][0].removeprefix("iretexturing/"))
        if f.stem == "batch_inference":
            check(nodes[382]["widgets_values"][0] == len(ids), "Batch count")
    print(f"OK: {len(ids)} reconstruction sets, {len(transfer)} transfer examples, {len(graphs)} graphs.")
    print("Offline checks only. Model weights and custom nodes require a ComfyUI environment.")


if __name__ == "__main__":
    main()
