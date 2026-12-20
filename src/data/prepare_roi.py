"""Crop YOLO bounding boxes into ROI patches and create leak-free train/val/test splits."""

from __future__ import annotations

import argparse
import csv
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as patches
import matplotlib.pyplot as plt
from PIL import Image


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RAW_DIR = REPO_ROOT / "data" / "raw"
DEFAULT_PROCESSED_DIR = REPO_ROOT / "data" / "processed"
DEFAULT_FIG_DIR = REPO_ROOT / "docs" / "figures"


def read_lines(path: Path) -> list[str]:
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def parse_yolo_label(label_path: Path) -> list[tuple[int, float, float, float, float]]:
    if not label_path.is_file():
        return []
    boxes = []
    for line in read_lines(label_path):
        parts = line.split()
        if len(parts) != 5:
            continue
        cls_id = int(parts[0])
        xc, yc, bw, bh = map(float, parts[1:])
        boxes.append((cls_id, xc, yc, bw, bh))
    return boxes


def stratified_image_split(
    train_filenames: list[str],
    labels_dir: Path,
    val_ratio: float = 0.15,
    seed: int = 42,
) -> tuple[list[str], list[str]]:
    """Split train_files.txt into train and val at the image_id level (zero leakage).

    Each image is bucketed by its rarest class so minority classes are represented
    in both train and val whenever at least 2 images contain that class.
    """
    rng = random.Random(seed)
    img_classes: dict[str, set[int]] = {}
    class_img_freq: Counter[int] = Counter()

    for fname in train_filenames:
        stem = Path(fname).stem
        boxes = parse_yolo_label(labels_dir / f"{stem}.txt")
        cls_set = {b[0] for b in boxes}
        img_classes[fname] = cls_set
        for c in cls_set:
            class_img_freq[c] += 1

    # Bucket each image by its rarest class (-1 if no boxes)
    buckets: dict[int, list[str]] = defaultdict(list)
    for fname in train_filenames:
        cls_set = img_classes[fname]
        if not cls_set:
            buckets[-1].append(fname)
        else:
            rarest = min(cls_set, key=lambda c: (class_img_freq[c], c))
            buckets[rarest].append(fname)

    train_split: list[str] = []
    val_split: list[str] = []

    # Process from rarest bucket to most frequent bucket
    sorted_bucket_keys = sorted(
        buckets.keys(),
        key=lambda k: (class_img_freq[k] if k >= 0 else 10**9, k),
    )

    for key in sorted_bucket_keys:
        imgs = sorted(buckets[key])
        rng.shuffle(imgs)
        n = len(imgs)
        if n <= 1:
            train_split.extend(imgs)
            continue
        n_val = max(1, int(round(n * val_ratio)))
        n_val = min(n_val, n - 1)  # Always keep at least 1 image in train
        val_split.extend(imgs[:n_val])
        train_split.extend(imgs[n_val:])

    return sorted(train_split), sorted(val_split)


def crop_and_save_rois(
    raw_dir: Path,
    processed_dir: Path,
    fig_dir: Path,
    val_ratio: float = 0.15,
    padding: float = 0.08,
    min_size: int = 12,
    seed: int = 42,
) -> dict:
    images_dir = raw_dir / "images"
    labels_dir = raw_dir / "labels"
    classes_code = read_lines(raw_dir / "classes.txt")
    classes_vie = read_lines(raw_dir / "classes_vie.txt")
    classes_en = read_lines(raw_dir / "classes_en.txt")

    train_all = read_lines(raw_dir / "split_dataset" / "train_files.txt")
    test_files = sorted(read_lines(raw_dir / "split_dataset" / "test_files.txt"))

    train_files, val_files = stratified_image_split(
        train_all, labels_dir=labels_dir, val_ratio=val_ratio, seed=seed
    )

    # Hard leak check before touching disk
    s_train, s_val, s_test = set(train_files), set(val_files), set(test_files)
    assert len(s_train & s_val) == 0, "Data leakage detected between train and val!"
    assert len(s_train & s_test) == 0, "Data leakage detected between train and test!"
    assert len(s_val & s_test) == 0, "Data leakage detected between val and test!"

    roi_root = processed_dir / "roi"
    processed_dir.mkdir(parents=True, exist_ok=True)
    fig_dir.mkdir(parents=True, exist_ok=True)

    split_map = {"train": train_files, "val": val_files, "test": test_files}
    metadata_rows: list[dict] = []
    stats = {
        "seed": seed,
        "val_ratio_target": val_ratio,
        "padding_ratio": padding,
        "min_size_px": min_size,
        "splits": {},
    }

    example_for_fig: tuple[Path, list[tuple[int, int, int, int, int]]] | None = None

    for split_name, file_list in split_map.items():
        kept_boxes = 0
        filtered_small_boxes = 0
        classes_present: set[int] = set()

        for fname in file_list:
            img_path = images_dir / fname
            stem = img_path.stem
            boxes = parse_yolo_label(labels_dir / f"{stem}.txt")
            if not boxes:
                continue

            with Image.open(img_path) as im:
                im_rgb = im.convert("RGB")
                img_w, img_h = im_rgb.size

                fig_boxes = []
                for idx, (cls_id, xc, yc, bw, bh) in enumerate(boxes):
                    raw_w = bw * img_w
                    raw_h = bh * img_h
                    if raw_w < min_size or raw_h < min_size:
                        filtered_small_boxes += 1
                        continue

                    pad_x = raw_w * padding
                    pad_y = raw_h * padding
                    x1 = max(0, int(round(xc * img_w - raw_w / 2 - pad_x)))
                    y1 = max(0, int(round(yc * img_h - raw_h / 2 - pad_y)))
                    x2 = min(img_w, int(round(xc * img_w + raw_w / 2 + pad_x)))
                    y2 = min(img_h, int(round(yc * img_h + raw_h / 2 + pad_y)))

                    crop_w = x2 - x1
                    crop_h = y2 - y1
                    if crop_w < min_size or crop_h < min_size:
                        filtered_small_boxes += 1
                        continue

                    out_cls_dir = roi_root / split_name / f"{cls_id:02d}"
                    out_cls_dir.mkdir(parents=True, exist_ok=True)
                    roi_filename = f"{stem}_box{idx:02d}_c{cls_id:02d}.jpg"
                    roi_path = out_cls_dir / roi_filename
                    im_rgb.crop((x1, y1, x2, y2)).save(roi_path, format="JPEG", quality=95)

                    kept_boxes += 1
                    classes_present.add(cls_id)
                    fig_boxes.append((cls_id, x1, y1, x2, y2))

                    metadata_rows.append(
                        {
                            "split": split_name,
                            "image_id": stem,
                            "source_image": fname,
                            "box_index": idx,
                            "class_id": cls_id,
                            "class_code": classes_code[cls_id],
                            "class_vie": classes_vie[cls_id],
                            "class_en": classes_en[cls_id],
                            "x1": x1,
                            "y1": y1,
                            "x2": x2,
                            "y2": y2,
                            "roi_width": crop_w,
                            "roi_height": crop_h,
                            "roi_rel_path": str(roi_path.relative_to(processed_dir).as_posix()),
                        }
                    )

                # Pick a clean multi-sign street image from train for Figure 3.2
                if (
                    split_name == "train"
                    and example_for_fig is None
                    and len(fig_boxes) == 3
                    and all((b[3] - b[1]) >= 28 and (b[4] - b[2]) >= 28 for b in fig_boxes)
                ):
                    example_for_fig = (img_path, fig_boxes)

        stats["splits"][split_name] = {
            "num_images": len(file_list),
            "num_rois_kept": kept_boxes,
            "num_rois_filtered_small": filtered_small_boxes,
            "num_classes_present": len(classes_present),
        }

    # Save metadata CSV
    meta_csv = processed_dir / "splits_metadata.csv"
    with meta_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(metadata_rows[0].keys()))
        writer.writeheader()
        writer.writerows(metadata_rows)

    # Save JSON summary to docs/figures/
    summary_json = fig_dir / "split_summary.json"
    total_kept = sum(v["num_rois_kept"] for v in stats["splits"].values())
    total_filtered = sum(v["num_rois_filtered_small"] for v in stats["splits"].values())
    stats["total_images_used"] = sum(v["num_images"] for v in stats["splits"].values())
    stats["total_rois_kept"] = total_kept
    stats["total_rois_filtered_small"] = total_filtered
    summary_json.write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")

    # Generate Figure 3.2: Crop ROI illustration
    if example_for_fig is not None:
        plot_crop_pipeline_figure(
            example_for_fig[0],
            example_for_fig[1],
            classes_code,
            classes_vie,
            fig_dir / "fig3_2_crop_roi_pipeline.png",
        )

    print("=" * 72)
    print("ROI CROP & LEAK-FREE SPLIT SUMMARY (seed=%d, padding=%.0f%%, min_size=%dpx)" % (seed, padding * 100, min_size))
    print("=" * 72)
    for split_name, info in stats["splits"].items():
        print(
            f"{split_name.upper():5s} | images={info['num_images']:4d} | "
            f"ROIs kept={info['num_rois_kept']:4d} | filtered(<{min_size}px)={info['num_rois_filtered_small']:3d} | "
            f"classes={info['num_classes_present']:2d}/52"
        )
    print("-" * 72)
    print(f"TOTAL | images={stats['total_images_used']:4d} | ROIs kept={total_kept:4d} | filtered={total_filtered:3d}")
    print(f"Metadata CSV : {meta_csv}")
    print(f"Summary JSON : {summary_json}")
    print(f"Figure 3.2   : {fig_dir / 'fig3_2_crop_roi_pipeline.png'}")
    return stats


def plot_crop_pipeline_figure(
    img_path: Path,
    boxes: list[tuple[int, int, int, int, int]],
    classes_code: list[str],
    classes_vie: list[str],
    out_path: Path,
) -> None:
    plt.rcParams["font.family"] = "DejaVu Sans"
    with Image.open(img_path) as im:
        im_rgb = im.convert("RGB")
        n = len(boxes)
        fig = plt.figure(figsize=(13, 5.2), dpi=300)
        gs = fig.add_gridspec(n, 2, width_ratios=[2.4, 1.0], wspace=0.18, hspace=0.35)

        ax_main = fig.add_subplot(gs[:, 0])
        ax_main.imshow(im_rgb)
        ax_main.set_title(
            f"Ảnh gốc đường phố ({img_path.name}, {im_rgb.width}×{im_rgb.height}) + Nhãn YOLO",
            fontsize=10.5,
            fontweight="bold",
        )
        ax_main.axis("off")

        palette = ["#FF2E2E", "#00E676", "#FFD600", "#00B0FF"]
        for i, (cls_id, x1, y1, x2, y2) in enumerate(boxes):
            color = palette[i % len(palette)]
            rect = patches.Rectangle((x1, y1), x2 - x1, y2 - y1, linewidth=2.0, edgecolor=color, facecolor="none")
            ax_main.add_patch(rect)
            ax_main.text(
                x1,
                max(10, y1 - 6),
                f"#{i + 1}: {classes_code[cls_id]}",
                color="white",
                fontsize=8.5,
                fontweight="bold",
                bbox=dict(facecolor=color, edgecolor="none", pad=1.5),
            )

            ax_crop = fig.add_subplot(gs[i, 1])
            crop = im_rgb.crop((x1, y1, x2, y2))
            ax_crop.imshow(crop)
            short_vie = classes_vie[cls_id] if len(classes_vie[cls_id]) <= 26 else classes_vie[cls_id][:23] + "..."
            ax_crop.set_title(
                f"ROI #{i + 1}: {classes_code[cls_id]} ({x2 - x1}×{y2 - y1} px)\n{short_vie}",
                fontsize=8.5,
            )
            ax_crop.axis("off")

        fig.suptitle(
            "Minh họa quy trình trích xuất vùng biển báo (Crop ROI + Padding 8%) từ nhãn YOLO",
            fontsize=12,
            fontweight="bold",
            y=0.98,
        )
        fig.savefig(out_path, dpi=300, bbox_inches="tight")
        plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Crop ROI patches and build leak-free train/val/test splits.")
    parser.add_argument("--raw-dir", type=Path, default=DEFAULT_RAW_DIR)
    parser.add_argument("--processed-dir", type=Path, default=DEFAULT_PROCESSED_DIR)
    parser.add_argument("--fig-dir", type=Path, default=DEFAULT_FIG_DIR)
    parser.add_argument("--val-ratio", type=float, default=0.15)
    parser.add_argument("--padding", type=float, default=0.08)
    parser.add_argument("--min-size", type=int, default=12)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    crop_and_save_rois(
        raw_dir=args.raw_dir,
        processed_dir=args.processed_dir,
        fig_dir=args.fig_dir,
        val_ratio=args.val_ratio,
        padding=args.padding,
        min_size=args.min_size,
        seed=args.seed,
    )


if __name__ == "__main__":
    main()
