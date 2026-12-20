# Nhật ký Bàn giao Dự án (`PROGRESS.md`)

> Tệp này được **bắt buộc cập nhật vào cuối mỗi phiên làm việc** theo quy trình `Plan → Execute → Verify → Handoff` trong [`AGENTS.md`](../AGENTS.md). Mọi AI Agent ở phiên chat mới đọc tệp này đầu tiên (ngay sau `AGENTS.md`) để tiếp nối công việc liền mạch.

---

## 1. Trạng thái Hiện tại (Current Status)

- **Ngày cập nhật gần nhất:** `2026-12-20`
- **Giai đoạn hiện tại:** `Phase 1 — Chuẩn bị Dữ liệu` (**Đã xong `P1.1`, `P1.2`, `P1.3`**) → Còn **`P1.4`** (`Blayy23`) trước khi bước sang **`Phase 2`**.
- **Tổng tiến độ Checklist (`docs/PLAN.md`):** `3 / 23` task đã hoàn thành & kiểm chứng thực tế (`P1.1`, `P1.2`, `P1.3`).
- **Kết quả thực tế đã kiểm chứng trong phiên này (`PeterWeeee`):**
  - **`P1.1` (`src/data/verify_raw.py`):** Đã sao chép dữ liệu đã giải nén từ `C:\ute\Digital Image Processing\archive` vào `data/raw/` (gitignored). Xác nhận đủ `3.216` ảnh `.jpg`, `3.216` tệp nhãn `.txt` (`3.191` có nhãn, `25` ảnh nền rỗng), `8.334` bounding box, `52` lớp khớp đủ 3 từ điển `classes*.txt`, `train_files.txt` (`2.552` ảnh) và `test_files.txt` (`639` ảnh) với `0` trùng lặp.
  - **`P1.2` (`src/data/eda.py`, `notebooks/01_eda_52_classes.ipynb`):**
    - Độ phân giải ảnh gốc thực tế: `960×540` (`2.364` ảnh), `1920×1080` (`813` ảnh), `540×960` (`39` ảnh).
    - Kích thước ROI (px): chiều rộng `min=6.0, median=34.0, mean=46.14, max=400.0`; chiều cao `min=5.0, median=33.45, mean=44.49, max=475.0`; có `430` box nhỏ `< 12px`.
    - Mất cân bằng lớp mạnh (`357.0×`): nhiều nhất `P.130` (`1.071` box), ít nhất `W.233` (`3` box); có `5` lớp hiếm `< 20` mẫu (`W.202b: 19`, `P.124b1: 16`, `W.203b: 11`, `W.246c: 5`, `W.233: 3`).
    - Đã xuất các artifact vào `docs/figures/`: `class_distribution.csv`, `eda_summary.json`, `fig3_1_class_distribution.png`, `fig1_1_sample_signs.png`.
  - **`P1.3` (`src/data/prepare_roi.py`):**
    - Tách `train / val` theo `image_id` (`seed=42`, ưu tiên phân tầng theo lớp hiếm, `0%` data leakage), giữ nguyên `test_files.txt`.
    - Crop ROI kèm `padding=8%`, lọc box nhỏ `< 12px` (`430` box bị lọc):
      - `TRAIN`: `2.169` ảnh → `5.369` ROI giữ lại (`296` lọc), **`52/52` lớp**.
      - `VAL`: `383` ảnh → `976` ROI giữ lại (`48` lọc), **`52/52` lớp**.
      - `TEST`: `639` ảnh → `1.559` ROI giữ lại (`86` lọc), **`52/52` lớp**.
      - **Tổng:** `3.191` ảnh → **`7.904` ROI** (`data/processed/roi/` và `data/processed/splits_metadata.csv`, gitignored).
    - Đã xuất `docs/figures/split_summary.json` và `docs/figures/fig3_2_crop_roi_pipeline.png`.

---

## 2. Các Quyết định Kỹ thuật & Quản lý Đã Chốt (Locked Decisions)

1. **Nguồn chân lý (Single Source of Truth):** `docs/YeuCau_DoAn_XuLyAnh.md` (5 trụ cột chấm điểm) và `docs/Nhom08_DeCuong_TieuLuan.md` (đề cương 8 chương, tối thiểu 40 trang, trích dẫn chuẩn IEEE).
2. **Nhân sự Nhóm 08 (3 thành viên, phân công cân bằng cả khối lượng lẫn chiều sâu thuật toán DIP + ML/DL — cập nhật `2026-12-20`):**
   - `PeterWeeee` (`204446363+PeterWeeee@users.noreply.github.com`) — Nguyễn Trí Thái (`24110330`): Data 52 lớp (`P1.1–P1.3`), DIP Phân đoạn/Hình học (`HSV + Morphology + Canny` ROI Detector + Temporal Smoothing — `P5.2`), PyTorch Dataset/Khung Train & `Custom CNN` (`P3.1`, `P3.2a`).
   - `Blayy23` (`Blayy23@users.noreply.github.com` — *cần bổ sung `<id>+`*) — Nguyễn Tất Độ (`24110200`): Kiểm định split & ảnh mẫu (`P1.4`), `HOG + HSV + SVM` (`P2.3`), `ResNet18` + Ablation DIP (`P3.3`), Evaluation & Error Analysis (`P4.1–P4.3`).
   - `Lypfy` (`Lypfy@users.noreply.github.com` — *cần bổ sung `<id>+`*) — Nguyễn Thành Thắng (`24110332`): DIP Nâng cao chất lượng (Denoise/Lab-CLAHE & Safe Augmentation — `P2.1`, `P2.2`), `MobileNetV2` (`P3.2b`), Inference Engine & Web Demo Upload + Camera giả lập (`P4.4`, `P5.1`, `P5.3`, `P5.4`).
3. **Thông số chuẩn hóa ROI đã chốt (`P1.3`):** `seed=42`, `val_ratio=0.15` (tách ở mức `image_id` theo lớp hiếm nhất trong ảnh), `padding=8%`, `min_size=12px`. Toàn bộ 3 tập `train/val/test` đều có đủ `52/52` lớp.
4. **Luật đặc thù bài toán biển báo:** Cấm dùng Horizontal Flip; không commit `data/raw/`, `data/processed/`, `models/*.pt|*.pth|*.joblib`; mọi số liệu trong `docs/EXPERIMENTS.md` và báo cáo phải lấy từ kết quả chạy thực tế.

---

## 3. Vấn đề / Lưu ý Hiện có (Open Issues & Notes)

- **Môi trường Python cho Phase 2–5:** Python hệ thống hiện tại (`3.13.5`) đã có `numpy`, `pillow`, `matplotlib`, nhưng **chưa cài** `opencv-python`, `scikit-image`, `scikit-learn`, `torch`, `torchvision`, `streamlit`. Cần tạo `.venv` và cài `requirements.txt` khi bắt đầu Phase 2.
- **GitHub Noreply Email có ID cho `Blayy23` và `Lypfy`:** Cần bổ sung mã `<id>+` tương ứng vào `docs/TEAM_SPLIT.md` trước khi commit các task của hai thành viên này (`P1.4`, `P2.3`, `P4.4`, `P5.1`...).
- **Lớp cực hiếm trong 52 lớp:** Dù cả `train`, `val` và `test` đều có đủ `52/52` lớp, các lớp `W.233` (3 mẫu) và `W.246c` (5 mẫu) có số mẫu rất ít → bắt buộc dùng **Weighted CrossEntropy / WeightedRandomSampler** và **Safe Data Augmentation** ở Phase 2–3, đồng thời báo cáo cả **Macro F1** và **Weighted F1**.

---

## 4. Bước Tiếp Theo Cần Làm Ngay (Next Actions)

- **Bước tiếp theo 1 (`P1.4` — `Blayy23`):** Viết và chạy `src/data/validate_splits.py` kiểm định chất lượng tập ROI (0 trùng `image_id`, không ảnh hỏng, kiểm tra phân bố lớp từng tập) và tạo thư mục ảnh mẫu nhẹ `web/sample_images/` (10–15 ảnh biển báo + 1–2 ảnh đường phố đại diện 5 nhóm QCVN).
- **Bước tiếp theo 2 (`P2.1` & `P2.2` — `Lypfy`):** Cài môi trường `.venv` (`opencv-python`, `scikit-image`, `scikit-learn`, `torch`, `torchvision`), xây dựng `src/preprocessing.py` (Denoising + Lab-CLAHE + Gamma Correction, 4 mức `L0–L3`) và `src/augmentation.py` (Safe Augmentation không dùng Horizontal Flip).
- **Bước tiếp theo 3 (song song, `P5.2` — `PeterWeeee`):** Xây dựng `src/roi_detector.py` (HSV Color Mask đỏ/xanh/vàng + Morphology Opening/Closing + Canny Edge/Contours + Temporal Smoothing) và xuất `fig2_1_color_spaces.png`, `fig2_3_canny_morphology.png`.

### Prompt gợi ý để dán vào Phiên Chat Tiếp Theo

```text
Hãy đọc AGENTS.md, docs/PROGRESS.md, docs/PLAN.md và docs/TEAM_SPLIT.md.
Phiên này thực hiện P1.4 (người phụ trách: Blayy23) và/hoặc P2.1–P2.2 (người phụ trách: Lypfy):
1. Viết và chạy src/data/validate_splits.py để kiểm định 0% data leakage, không ảnh hỏng trong data/processed/roi/ và trích xuất bộ ảnh mẫu nhẹ vào web/sample_images/ (P1.4).
2. Kiểm tra/cài đặt thư viện trong requirements.txt (OpenCV, scikit-image, scikit-learn, PyTorch) và triển khai src/preprocessing.py (P2.1) + src/augmentation.py không dùng Horizontal Flip (P2.2), kèm xuất hình minh họa vào docs/figures/.
Nhớ kiểm chứng chạy thực tế đầy đủ trước khi tick [x] trong docs/PLAN.md và cập nhật docs/PROGRESS.md ở cuối phiên.
```
