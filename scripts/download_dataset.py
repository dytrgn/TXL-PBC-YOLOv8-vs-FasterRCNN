"""Fetch or import the official TXL-PBC dataset; validate the raw YOLO split."""
import argparse
import math
from pathlib import Path
import shutil
import subprocess
import tempfile
import zipfile

SOURCE = "https://github.com/lugan113/TXL-PBC_Dataset.git"
EXPECTED = {"train": 882, "val": 252, "test": 126}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp"}


def validate(root):
    """Require a one-to-one pairing and syntactically valid YOLO boxes."""
    counts = {}
    rows = 0
    for split, expected in EXPECTED.items():
        images = root / "images" / split
        labels = root / "labels" / split
        if not images.is_dir() or not labels.is_dir():
            raise ValueError(f"Missing directories for {split}: {root}")
        image_files = [p for p in images.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTS]
        label_files = [p for p in labels.iterdir() if p.is_file() and p.suffix.lower() == ".txt"]
        im = {p.stem for p in image_files}
        lab = {p.stem for p in label_files}
        if len(image_files) != expected or len(im) != expected:
            raise ValueError(f"{split}: expected {expected} unique images, found {len(image_files)}")
        if im != lab or len(label_files) != len(lab):
            raise ValueError(f"{split}: image/label mismatch ({len(im-lab)} missing, {len(lab-im)} extra)")
        for label in label_files:
            for lineno, line in enumerate(label.read_text(encoding="utf-8-sig").splitlines(), 1):
                if not line.strip():
                    continue
                try:
                    cls, x, y, w, h = line.split()
                    coords = tuple(map(float, (x, y, w, h)))
                    if cls not in {"0", "1", "2"} or not all(math.isfinite(v) and 0 <= v <= 1 for v in coords) or coords[2] <= 0 or coords[3] <= 0:
                        raise ValueError("invalid class or normalized box")
                except ValueError as exc:
                    raise ValueError(f"{label}:{lineno}: {exc}") from exc
                rows += 1
        counts[split] = len(im)
    if sum(counts.values()) != 1260:
        raise ValueError("Expected 1260 images")
    print(f"Validated {counts}; {sum(counts.values())} images; {rows} raw label rows")
    return counts


def extract_archive(archive, destination):
    with zipfile.ZipFile(archive) as z:
        base = destination.resolve()
        for member in z.infolist():
            target = (base / member.filename).resolve()
            if not target.is_relative_to(base):
                raise ValueError(f"Unsafe archive path: {member.filename}")
        z.extractall(base)


def find_dataset(base):
    candidates = [p for p in [base, *base.rglob("TXL-PBC")] if (p / "images").is_dir() and (p / "labels").is_dir()]
    if len(candidates) != 1:
        raise ValueError(f"Expected one TXL-PBC dataset root, found {len(candidates)}")
    return candidates[0]


def prepare(output, archive=None):
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        validate(output)
        print(f"Existing dataset retained: {output}")
        return
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="txl-pbc-") as tmp:
        base = Path(tmp) / "source"
        if archive:
            base.mkdir()
            extract_archive(archive, base)
        else:
            subprocess.run(["git", "clone", "--depth", "1", SOURCE, str(base)], check=True)
        dataset = find_dataset(base)
        validate(dataset)
        output.mkdir(parents=True, exist_ok=True)
        shutil.copytree(dataset, output, dirs_exist_ok=True)
        for name in ("LICENSE.txt", "LICENSE", "README.md"):
            source = dataset.parent / name
            if source.is_file() and not (output / name).exists():
                shutil.copy2(source, output / name)
        print(f"Dataset available at {output}")
        print("Raw labels preserved. Run notebook audit/deduplication separately.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("data/TXL-PBC"))
    parser.add_argument("--archive", type=Path, help="Optional existing official dataset ZIP")
    args = parser.parse_args()
    try:
        prepare(args.output_dir.resolve(), args.archive)
    except (OSError, ValueError, zipfile.BadZipFile, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Dataset preparation failed: {exc}\n")


if __name__ == "__main__":
    main()
