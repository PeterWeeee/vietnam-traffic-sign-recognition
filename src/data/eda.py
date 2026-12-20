"""Exploratory Data Analysis (EDA) for the 52-class Vietnamese Traffic Signs dataset."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RAW_DIR = REPO_ROOT / "data" / "raw"
DEFAULT_FIG_DIR = REPO_ROOT / "docs" / "figures"


def read_lines(path: Path) -> list[str]:
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def infer_qcvn_group(code: str) -> str:
    if code.startswith(("P.", "B.", "DP.")):
        return "Biển báo cấm (P/B)"
    if code.startswith("W."):
        return "Biển nguy hiểm (W)"
    if code.startswith("R."):
        return "Biển hiệu lệnh (R)"
    if code.startswith("I."):
        return "Biển chỉ dẫn (I)"
    return "Biển phụ & Khác (S/Camera)"


def run_eda(raw_dir: Path, fig_dir: Path) -> dict:
    fig_dir.mkdir(parents=True, exist_ok=True)

    classes_code = read_lines(raw_dir / "classes.txt")
    classes_en = read_lines(raw_dir / "classes_en.txt")
    classes_vie = read_lines(raw_dir / "classes_vie.txt")
    num_classes = len(classes_code)

    images_dir = raw_dir / "images"
    labels_dir = raw_dir / "labels"
    image_files = sorted(images_dir.glob("*.jpg"))

    resolution_counter: Counter[tuple[int, int]] = Counter()
    box_counts = Counter()
    image_presence: dict[int, set[str]] = defaultdict(set)
    roi_widths: list[float] = []
    roi_heights: list[float] = []
    roi_areas: list[float] = []
    boxes_per_image: list[int] = []
    empty_label_images = 0

    # Keep best (largest) ROI candidate per class for crisp sample grid
    best_sample_per_class: dict[int, tuple[float, Path, tuple[int, int, int, int]]] = {}

    for img_path in image_files:
        with Image.open(img_path) as im:
            img_w, img_h = im.size
        resolution_counter[(img_w, img_h)] += 1

        lbl_path = labels_dir / f"{img_path.stem}.txt"
        lines = read_lines(lbl_path) if lbl_path.is_file() else []
        if not lines:
            empty_label_images += 1
            boxes_per_image.append(0)
            continue

        boxes_per_image.append(len(lines))
        for line in lines:
            parts = line.split()
            if len(parts) != 5:
                continue
            cls_id = int(parts[0])
            xc, yc, bw, bh = map(float, parts[1:])
            pw = bw * img_w
            ph = bh * img_h
            area = pw * ph

            box_counts[cls_id] += 1
            image_presence[cls_id].add(img_path.stem)
            roi_widths.append(pw)
            roi_heights.append(ph)
            roi_areas.append(area)

            # Save largest crisp ROI per class (with small 8% padding)
            pad_x = pw * 0.08
            pad_y = ph * 0.08
            x1 = max(0, int(round(xc * img_w - pw / 2 - pad_x)))
            y1 = max(0, int(round(yc * img_h - ph / 2 - pad_y)))
            x2 = min(img_w, int(round(xc * img_w + pw / 2 + pad_x)))
            y2 = min(img_h, int(round(yc * img_h + ph / 2 + pad_y)))
            prev = best_sample_per_class.get(cls_id)
            if prev is None or area > prev[0]:
                best_sample_per_class[cls_id] = (area, img_path, (x1, y1, x2, y2))

    total_images = len(image_files)
    total_boxes = sum(box_counts.values())

    # Build per-class records
    rows = []
    for cls_id in range(num_classes):
        cnt = box_counts.get(cls_id, 0)
        img_cnt = len(image_presence.get(cls_id, set()))
        rows.append(
            {
                "class_id": cls_id,
                "code": classes_code[cls_id],
                "name_vie": classes_vie[cls_id],
                "name_en": classes_en[cls_id],
                "group": infer_qcvn_group(classes_code[cls_id]),
                "box_count": cnt,
                "image_count": img_cnt,
                "pct_of_boxes": round((cnt / total_boxes * 100.0) if total_boxes else 0.0, 3),
                "is_rare_lt20": cnt < 20,
            }
        )

    rows_sorted = sorted(rows, key=lambda r: r["box_count"], reverse=True)

    # Save CSV
    csv_path = fig_dir / "class_distribution.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows_sorted[0].keys()))
        writer.writeheader()
        writer.writerows(rows_sorted)

    # Summary statistics
    w_arr = np.array(roi_widths, dtype=np.float64)
    h_arr = np.array(roi_heights, dtype=np.float64)
    rare_classes = [r for r in rows_sorted if r["is_rare_lt20"]]
    small_boxes_lt12 = int(np.sum((w_arr < 12) | (h_arr < 12)))
    group_counter = Counter(r["group"] for r in rows)
    group_box_counter: Counter[str] = Counter()
    for r in rows:
        group_box_counter[r["group"]] += r["box_count"]

    summary = {
        "total_images": total_images,
        "labeled_images": total_images - empty_label_images,
        "empty_label_images": empty_label_images,
        "num_classes": num_classes,
        "total_boxes": total_boxes,
        "avg_boxes_per_labeled_image": round(total_boxes / max(1, total_images - empty_label_images), 3),
        "max_boxes_in_single_image": int(max(boxes_per_image)) if boxes_per_image else 0,
        "image_resolutions": {f"{w}x{h}": c for (w, h), c in resolution_counter.most_common()},
        "roi_width_px": {
            "min": round(float(w_arr.min()), 2),
            "p10": round(float(np.percentile(w_arr, 10)), 2),
            "median": round(float(np.median(w_arr)), 2),
            "mean": round(float(w_arr.mean()), 2),
            "p90": round(float(np.percentile(w_arr, 90)), 2),
            "max": round(float(w_arr.max()), 2),
        },
        "roi_height_px": {
            "min": round(float(h_arr.min()), 2),
            "p10": round(float(np.percentile(h_arr, 10)), 2),
            "median": round(float(np.median(h_arr)), 2),
            "mean": round(float(h_arr.mean()), 2),
            "p90": round(float(np.percentile(h_arr, 90)), 2),
            "max": round(float(h_arr.max()), 2),
        },
        "small_boxes_lt_12px": small_boxes_lt12,
        "most_frequent_class": rows_sorted[0],
        "least_frequent_class": rows_sorted[-1],
        "imbalance_ratio_max_to_min": round(rows_sorted[0]["box_count"] / max(1, rows_sorted[-1]["box_count"]), 2),
        "num_rare_classes_lt20": len(rare_classes),
        "rare_classes_lt20": [
            {"class_id": r["class_id"], "code": r["code"], "name_vie": r["name_vie"], "box_count": r["box_count"]}
            for r in rare_classes
        ],
        "qcvn_group_class_counts": dict(group_counter),
        "qcvn_group_box_counts": dict(group_box_counter),
    }

    summary_path = fig_dir / "eda_summary.json"
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    # Plot 1: 52-class distribution horizontal bar chart (fig3_1)
    plot_class_distribution(rows_sorted, fig_dir / "fig3_1_class_distribution.png")

    # Plot 2: Representative sample grid across QCVN groups (fig1_1)
    plot_sample_grid(rows_sorted, best_sample_per_class, fig_dir / "fig1_1_sample_signs.png")

    # Console summary
    print("=" * 72)
    print("EDA SUMMARY — VIETNAMESE TRAFFIC SIGNS (52 CLASSES)")
    print("=" * 72)
    print(f"Total images       : {summary['total_images']} (labeled: {summary['labeled_images']}, empty: {summary['empty_label_images']})")
    print(f"Image resolutions  : {summary['image_resolutions']}")
    print(f"Total ROI boxes    : {summary['total_boxes']} (avg {summary['avg_boxes_per_labeled_image']}/labeled img, max {summary['max_boxes_in_single_image']})")
    print(f"ROI width (px)     : min={summary['roi_width_px']['min']}, median={summary['roi_width_px']['median']}, mean={summary['roi_width_px']['mean']}, max={summary['roi_width_px']['max']}")
    print(f"ROI height (px)    : min={summary['roi_height_px']['min']}, median={summary['roi_height_px']['median']}, mean={summary['roi_height_px']['mean']}, max={summary['roi_height_px']['max']}")
    print(f"Tiny ROIs (<12px)  : {small_boxes_lt12}")
    print(f"Top class          : {rows_sorted[0]['code']} ({rows_sorted[0]['name_vie']}) = {rows_sorted[0]['box_count']} boxes")
    print(f"Bottom class       : {rows_sorted[-1]['code']} ({rows_sorted[-1]['name_vie']}) = {rows_sorted[-1]['box_count']} boxes")
    print(f"Imbalance ratio    : {summary['imbalance_ratio_max_to_min']}x")
    print(f"Rare classes (<20) : {len(rare_classes)} classes -> {[r['code'] + ':' + str(r['box_count']) for r in rare_classes]}")
    print(f"Saved CSV          : {csv_path}")
    print(f"Saved JSON         : {summary_path}")
    print(f"Saved Figure 3.1   : {fig_dir / 'fig3_1_class_distribution.png'}")
    print(f"Saved Figure 1.1   : {fig_dir / 'fig1_1_sample_signs.png'}")
    return summary


def plot_class_distribution(rows_sorted: list[dict], out_path: Path) -> None:
    plt.rcParams["font.family"] = "DejaVu Sans"
    group_colors = {
        "Biển báo cấm (P/B)": "#D62728",
        "Biển nguy hiểm (W)": "#FF9900",
        "Biển hiệu lệnh (R)": "#1F77B4",
        "Biển chỉ dẫn (I)": "#2CA02C",
        "Biển phụ & Khác (S/Camera)": "#7F7F7F",
    }

    labels = [f"{r['code']} ({r['class_id']})" for r in rows_sorted][::-1]
    counts = [r["box_count"] for r in rows_sorted][::-1]
    colors = [group_colors[r["group"]] for r in rows_sorted][::-1]

    fig, ax = plt.subplots(figsize=(12, 14), dpi=300)
    y_pos = np.arange(len(labels))
    bars = ax.barh(y_pos, counts, color=colors, edgecolor="none", height=0.78)

    ax.axvline(20, color="#333333", linestyle="--", linewidth=1.0, alpha=0.8, label="Ngưỡng lớp hiếm (< 20 mẫu)")
    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=8)
    ax.set_xlabel("Số lượng vùng biển báo (ROI bounding boxes)", fontsize=10, fontweight="bold")
    ax.set_title(
        "Phân bố số lượng mẫu (ROI) của 52 lớp biển báo giao thông Việt Nam",
        fontsize=12,
        fontweight="bold",
        pad=12,
    )
    ax.set_xlim(0, max(counts) * 1.12)
    ax.grid(axis="x", linestyle=":", alpha=0.5)

    for bar, cnt in zip(bars, counts):
        ax.text(cnt + max(counts) * 0.008, bar.get_y() + bar.get_height() / 2, str(cnt), va="center", fontsize=7.5)

    handles = [
        plt.Rectangle((0, 0), 1, 1, color=col, label=grp) for grp, col in group_colors.items()
    ]
    handles.append(plt.Line2D([0], [0], color="#333333", linestyle="--", linewidth=1.0, label="Ngưỡng lớp hiếm (20 mẫu)"))
    ax.legend(handles=handles, loc="lower right", fontsize=8.5, frameon=True)

    fig.tight_layout()
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


def plot_sample_grid(
    rows_sorted: list[dict],
    best_sample_per_class: dict[int, tuple[float, Path, tuple[int, int, int, int]]],
    out_path: Path,
) -> None:
    plt.rcParams["font.family"] = "DejaVu Sans"
    # Pick 15 diverse representative classes across all 5 QCVN groups (3 per group where available)
    by_group: dict[str, list[dict]] = defaultdict(list)
    for r in rows_sorted:
        if r["class_id"] in best_sample_per_class:
            by_group[r["group"]].append(r)

    group_order = [
        "Biển báo cấm (P/B)",
        "Biển nguy hiểm (W)",
        "Biển hiệu lệnh (R)",
        "Biển chỉ dẫn (I)",
        "Biển phụ & Khác (S/Camera)",
    ]
    selected: list[dict] = []
    for grp in group_order:
        selected.extend(by_group[grp][:3])
    selected = selected[:15]

    fig, axes = plt.subplots(3, 5, figsize=(13, 8.2), dpi=300)
    axes_flat = axes.ravel()
    for ax, r in zip(axes_flat, selected):
        _, img_path, box = best_sample_per_class[r["class_id"]]
        with Image.open(img_path) as im:
            crop = im.crop(box).convert("RGB")
        ax.imshow(crop)
        short_vie = r["name_vie"] if len(r["name_vie"]) <= 28 else r["name_vie"][:25] + "..."
        ax.set_title(f"{r['code']}\n{short_vie}\n(n={r['box_count']})", fontsize=8, pad=4)
        ax.axis("off")

    for ax in axes_flat[len(selected):]:
        ax.axis("off")

    fig.suptitle(
        "Minh họa 15 lớp biển báo giao thông Việt Nam tiêu biểu theo 5 nhóm QCVN",
        fontsize=12,
        fontweight="bold",
        y=0.98,
    )
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run EDA on 52-class Vietnamese Traffic Signs dataset.")
    parser.add_argument("--raw-dir", type=Path, default=DEFAULT_RAW_DIR)
    parser.add_argument("--fig-dir", type=Path, default=DEFAULT_FIG_DIR)
    args = parser.parse_args()
    run_eda(args.raw_dir, args.fig_dir)


if __name__ == "__main__":
    main()
