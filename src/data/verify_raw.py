"""Verify integrity of the raw Vietnamese Traffic Signs dataset in data/raw/."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RAW_DIR = REPO_ROOT / "data" / "raw"


def read_lines(path: Path) -> list[str]:
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def verify_raw_dataset(raw_dir: Path) -> bool:
    print(f"[INFO] Verifying raw dataset at: {raw_dir}")
    ok = True

    required_dirs = ["images", "labels", "split_dataset"]
    required_files = [
        "classes.txt",
        "classes_en.txt",
        "classes_vie.txt",
        "split_dataset/train_files.txt",
        "split_dataset/test_files.txt",
    ]

    for rel in required_dirs:
        p = raw_dir / rel
        if not p.is_dir():
            print(f"[ERROR] Missing required directory: {p}")
            ok = False

    for rel in required_files:
        p = raw_dir / rel
        if not p.is_file():
            print(f"[ERROR] Missing required file: {p}")
            ok = False

    if not ok:
        return False

    # 1. Verify class dictionaries
    classes_code = read_lines(raw_dir / "classes.txt")
    classes_en = read_lines(raw_dir / "classes_en.txt")
    classes_vie = read_lines(raw_dir / "classes_vie.txt")
    print(
        f"[OK] Class dictionaries: classes.txt={len(classes_code)}, "
        f"classes_en.txt={len(classes_en)}, classes_vie.txt={len(classes_vie)}"
    )
    if not (len(classes_code) == len(classes_en) == len(classes_vie) == 52):
        print("[ERROR] Expected exactly 52 classes in all three classes*.txt files.")
        ok = False

    # 2. Verify images & labels
    images_dir = raw_dir / "images"
    labels_dir = raw_dir / "labels"
    image_files = sorted(images_dir.glob("*.jpg"))
    label_files = sorted(labels_dir.glob("*.txt"))

    image_stems = {p.stem for p in image_files}
    label_stems = {p.stem for p in label_files}
    missing_labels = image_stems - label_stems
    missing_images = label_stems - image_stems

    print(f"[OK] Images (.jpg): {len(image_files)} | Labels (.txt): {len(label_files)}")
    if missing_labels:
        print(f"[ERROR] Images missing labels: {len(missing_labels)}")
        ok = False
    if missing_images:
        print(f"[ERROR] Labels missing images: {len(missing_images)}")
        ok = False

    # 3. Validate YOLO label syntax and count bounding boxes
    empty_label_files = 0
    total_boxes = 0
    invalid_lines = 0
    num_classes = len(classes_code)

    for lbl_path in label_files:
        lines = read_lines(lbl_path)
        if not lines:
            empty_label_files += 1
            continue
        for line in lines:
            parts = line.split()
            if len(parts) != 5:
                invalid_lines += 1
                continue
            try:
                cls_id = int(parts[0])
                xc, yc, w, h = map(float, parts[1:])
            except ValueError:
                invalid_lines += 1
                continue
            if not (0 <= cls_id < num_classes and 0.0 <= xc <= 1.0 and 0.0 <= yc <= 1.0 and 0.0 < w <= 1.0 and 0.0 < h <= 1.0):
                invalid_lines += 1
                continue
            total_boxes += 1

    print(
        f"[OK] Total YOLO boxes: {total_boxes} | "
        f"Non-empty label files: {len(label_files) - empty_label_files} | "
        f"Empty label files: {empty_label_files}"
    )
    if invalid_lines > 0:
        print(f"[ERROR] Found {invalid_lines} invalid YOLO label lines.")
        ok = False

    # 4. Verify split_dataset files
    train_files = read_lines(raw_dir / "split_dataset" / "train_files.txt")
    test_files = read_lines(raw_dir / "split_dataset" / "test_files.txt")
    train_set = set(train_files)
    test_set = set(test_files)
    overlap = train_set & test_set

    missing_train_imgs = [f for f in train_files if not (images_dir / f).is_file()]
    missing_test_imgs = [f for f in test_files if not (images_dir / f).is_file()]

    print(
        f"[OK] Predefined splits: train_files.txt={len(train_files)} | "
        f"test_files.txt={len(test_files)} | overlap={len(overlap)}"
    )
    if overlap:
        print(f"[ERROR] Overlap between train_files.txt and test_files.txt: {len(overlap)}")
        ok = False
    if missing_train_imgs or missing_test_imgs:
        print(
            f"[ERROR] Missing images referenced by splits: "
            f"train={len(missing_train_imgs)}, test={len(missing_test_imgs)}"
        )
        ok = False

    unassigned = image_stems - {Path(f).stem for f in (train_set | test_set)}
    print(f"[INFO] Images not listed in train/test split files (e.g. empty-label backgrounds): {len(unassigned)}")

    if ok:
        print("[SUCCESS] Raw dataset verification PASSED.")
    else:
        print("[FAILED] Raw dataset verification FAILED.")
    return ok


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify raw Vietnamese Traffic Signs dataset.")
    parser.add_argument(
        "--raw-dir",
        type=Path,
        default=DEFAULT_RAW_DIR,
        help="Path to raw dataset directory (default: data/raw).",
    )
    args = parser.parse_args()
    return 0 if verify_raw_dataset(args.raw_dir) else 1


if __name__ == "__main__":
    sys.exit(main())
