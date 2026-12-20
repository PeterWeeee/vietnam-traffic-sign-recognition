# Kế hoạch Triển khai Đồ án (`PLAN.md`)

> Kế hoạch chia thành **6 Phase** bám sát **5 trụ cột chấm điểm bắt buộc** trong [`docs/YeuCau_DoAn_XuLyAnh.md`](YeuCau_DoAn_XuLyAnh.md) và đề cương 8 chương trong [`docs/Nhom08_DeCuong_TieuLuan.md`](Nhom08_DeCuong_TieuLuan.md).
>
> **Quy tắc đánh dấu `[x]`:** AI Agent **CHỈ** được đổi `- [ ]` thành `- [x]` sau khi đã chạy kiểm chứng thực tế và thỏa mãn **100% Tiêu chí hoàn thành (Definition of Done)** của Task đó, đồng thời cập nhật `docs/PROGRESS.md` (và `docs/EXPERIMENTS.md` nếu là task thí nghiệm).

---

## Bản đồ Ánh xạ 6 Phase ↔ 5 Trụ cột Chấm điểm

| Phase | Trọng tâm triển khai | Trụ cột chấm điểm tương ứng (`YeuCau_DoAn_XuLyAnh.md`) |
| :--- | :--- | :--- |
| **Phase 1** | Chuẩn bị dữ liệu, thống kê 52 lớp, crop ROI & chia tập `train/val/test` | Trụ cột 1: Có dataset hình ảnh thực tế |
| **Phase 2** | Pipeline tiền xử lý DIP, Safe Augmentation & Classical Baseline (`HOG+SVM`) | Trụ cột 1 + Trụ cột 2: Tiền xử lý & Mô hình cổ điển |
| **Phase 3** | Huấn luyện Deep Learning (`Custom CNN`, `MobileNetV2`, `ResNet18`) & Ablation DIP | Trụ cột 2: Mô hình Deep Learning hoàn chỉnh |
| **Phase 4** | Đánh giá khoa học, so sánh, biểu đồ, minh họa đúng/sai, phân tích lỗi & Inference Engine | Trụ cột 5: Đánh giá kết quả bắt buộc |
| **Phase 5** | Web Demo upload ảnh biển báo + Camera xe máy/xe hơi giả lập | Trụ cột 4: Demo ứng dụng chạy thực tế |
| **Phase 6** | Tổng hợp số liệu, hình ảnh, pseudo-code & Báo cáo ≥ 40 trang chuẩn IEEE | Trụ cột 3: Báo cáo chuẩn khoa học (8 chương) |

---

## Phase 1: Chuẩn bị Dữ liệu, Thống kê 52 Lớp, Crop ROI & Chia Tập

- [x] **P1.1 — Giải nén & kiểm tra tính toàn vẹn bộ dữ liệu gốc**
  - **Người phụ trách:** `PeterWeeee` (Nguyễn Trí Thái)
  - **Đầu vào (Input):** Tệp nén `archive` (Kaggle `maitam/vietnamese-traffic-signs`), [`data/README.md`](../data/README.md).
  - **Đầu ra (Output):** Thư mục cục bộ `data/raw/` (gitignored) chứa `images/`, `labels/`, `classes.txt`, `classes_en.txt`, `classes_vie.txt`, `split_dataset/train_files.txt`, `split_dataset/test_files.txt`; script kiểm tra `src/data/verify_raw.py`.
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Chạy `python src/data/verify_raw.py` thành công (exit code `0`), xác nhận số lượng ảnh `.jpg`, tệp nhãn `.txt`, `52` lớp trong cả 3 file `classes*.txt` và các file trong `split_dataset/`.
    2. Chạy `git status` xác nhận `data/raw/` không bị track bởi Git.

- [x] **P1.2 — Khám phá dữ liệu (EDA) & thống kê phân bố 52 lớp**
  - **Người phụ trách:** `PeterWeeee` (Nguyễn Trí Thái)
  - **Đầu vào (Input):** Dữ liệu trong `data/raw/` đã xác minh ở `P1.1`.
  - **Đầu ra (Output):** `src/data/eda.py`, `notebooks/01_eda_52_classes.ipynb`, bảng thống kê `docs/figures/class_distribution.csv`, biểu đồ phân bố 52 lớp `docs/figures/fig3_1_class_distribution.png`, lưới ảnh mẫu `docs/figures/fig1_1_sample_signs.png`.
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Script chạy thành công, in chính xác tổng số ảnh, số ảnh không nhãn, tổng số ROI bounding box, kích thước ảnh (`width × height`), phân bố kích thước ROI (min/median/max) và số mẫu từng lớp trong 52 lớp (nhận diện rõ các lớp hiếm `< 20` mẫu).
    2. Các tệp biểu đồ/CSV sinh ra tồn tại, đọc được và không rỗng.

- [x] **P1.3 — Crop ROI từ nhãn YOLO & chia tập `train / val / test` chống rò rỉ dữ liệu**
  - **Người phụ trách:** `PeterWeeee` (Nguyễn Trí Thái)
  - **Đầu vào (Input):** `data/raw/images/`, `data/raw/labels/`, `data/raw/split_dataset/train_files.txt` & `test_files.txt`.
  - **Đầu ra (Output):** `src/data/prepare_roi.py`, thư mục ảnh ROI đã crop `data/processed/roi/{train,val,test}/<class_id>/*.jpg` (gitignored), tệp metadata `data/processed/splits_metadata.csv` và báo cáo thống kê split `docs/figures/split_summary.json`, hình minh họa quy trình crop `docs/figures/fig3_2_crop_roi_pipeline.png`.
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Tách `train` (~85%) và `val` (~15%) từ `train_files.txt` theo `image_id` (mức ảnh gốc, `seed=42`, ưu tiên phân tầng theo lớp hiếm); giữ nguyên `test_files.txt` làm tập `test` độc lập.
    2. Crop ROI kèm padding biên (`5–10%`), ghi rõ ngưỡng lọc box quá nhỏ (nếu có) và tổng số box giữ lại/loại bỏ.
    3. Chạy script thành công và sinh đủ 3 tập `train/val/test` cùng `splits_metadata.csv`.

- [ ] **P1.4 — Kiểm định chất lượng tập ROI & tạo bộ ảnh mẫu chuẩn cho Demo/Báo cáo**
  - **Người phụ trách:** `Blayy23` (Nguyễn Tất Độ)
  - **Đầu vào (Input):** `data/processed/roi/` và `data/processed/splits_metadata.csv` từ `P1.3`.
  - **Đầu ra (Output):** `src/data/validate_splits.py`, thư mục ảnh mẫu nhẹ `web/sample_images/` (10–15 ảnh biển báo + 1–2 ảnh đường phố toàn cảnh đại diện các nhóm P/W/R/I/S dùng cho Demo, dung lượng nhỏ).
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Chạy `python src/data/validate_splits.py` xác nhận **0 trùng lặp `image_id`** giữa `train`, `val` và `test` (0% data leakage).
    2. Xác nhận không có ảnh hỏng (`corrupted image`), thống kê rõ lớp nào có mặt trong từng tập và cảnh báo nếu lớp cực hiếm thiếu mẫu ở `val`/`test`.

---

## Phase 2: Tiền xử lý Ảnh số (DIP), Augmentation An toàn & Classical Baseline

- [ ] **P2.1 — Xây dựng module Tiền xử lý ảnh số nâng cao (DIP Enhancement Pipeline)**
  - **Người phụ trách:** `Lypfy` (Nguyễn Thành Thắng)
  - **Đầu vào (Input):** Yêu cầu DIP trong `docs/YeuCau_DoAn_XuLyAnh.md` & `docs/Nhom08_DeCuong_TieuLuan.md`, ảnh ROI từ Phase 1.
  - **Đầu ra (Output):** `src/preprocessing.py` (hỗ trợ cấu hình bật/tắt: Gaussian/Median Denoising, CLAHE trên kênh L của CIE Lab, Gamma Correction, Resize `64×64` / `224×224`, Normalize), hình minh họa `docs/figures/fig2_2_denoise_clahe.png`.
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Chạy unit/smoke test trên ít nhất 10 ảnh ROI thật với đầy đủ 4 cấu hình tiền xử lý (Mức 0: Resize+Norm, Mức 1: +Denoise, Mức 2: +CLAHE, Mức 3: +Denoise+CLAHE) không lỗi, đúng shape & dtype.
    2. Xuất được hình so sánh trực quan trước/sau xử lý lưu trong `docs/figures/`.

- [ ] **P2.2 — Xây dựng Pipeline Data Augmentation an toàn cho biển báo giao thông**
  - **Người phụ trách:** `Lypfy` (Nguyễn Thành Thắng)
  - **Đầu vào (Input):** Quy tắc cấm Horizontal Flip trong `AGENTS.md` và `docs/YeuCau_DoAn_XuLyAnh.md`.
  - **Đầu ra (Output):** `src/augmentation.py` (xoay góc nhỏ `±10°–15°`, Brightness/Contrast jitter, Motion Blur nhẹ, Gaussian Noise nhẹ, Shift/Scale/Perspective nhẹ — **KHÔNG** có Horizontal Flip), hình minh họa `docs/figures/fig3_3_safe_augmentation.png`.
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Xác nhận qua kiểm tra code & test rằng không có bất kỳ phép `HorizontalFlip` / `flipCode=1` nào.
    2. Chạy script sinh hình minh họa biến đổi trên các biển báo có hướng (`P.123a`, `R.302a`, `W.201*`) bảo toàn đúng hướng mũi tên.

- [ ] **P2.3 — Trích xuất đặc trưng cổ điển (`HOG + HSV Color Histogram`) & huấn luyện Baseline (`SVM` / `Random Forest`)**
  - **Người phụ trách:** `Blayy23` (Nguyễn Tất Độ)
  - **Đầu vào (Input):** Tập ROI `train/val/test` (`P1.3`), `src/preprocessing.py` (`P2.1`).
  - **Đầu ra (Output):** `src/features.py` (HOG + HSV Color Histogram), `src/train_classical.py`, trọng số cục bộ `models/hog_svm_baseline.joblib` (gitignored), hình trực quan hóa HOG `docs/figures/fig2_4_hog_visualization.png`, log kết quả thực nghiệm ghi vào `docs/EXPERIMENTS.md` (`EXP-001`, tùy chọn `EXP-002` Random Forest).
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Chạy huấn luyện trên tập `train`, chọn tham số trên `val`, đánh giá trên `test` (chỉ fit `StandardScaler` trên `train`).
    2. Ghi đầy đủ `Accuracy`, `Macro/Weighted Precision–Recall–F1` và `Latency (ms/ảnh)` từ output chạy thật vào `docs/EXPERIMENTS.md`.

---

## Phase 3: Huấn luyện Mô hình Deep Learning & Ablation Tiền xử lý

- [ ] **P3.1 — Xây dựng PyTorch Dataset, DataLoader & chiến lược xử lý mất cân bằng 52 lớp**
  - **Người phụ trách:** `PeterWeeee` (Nguyễn Trí Thái)
  - **Đầu vào (Input):** `data/processed/splits_metadata.csv`, `src/preprocessing.py`, `src/augmentation.py`.
  - **Đầu ra (Output):** `src/dataset.py` (hỗ trợ chọn cấu hình tiền xử lý Mức 0–3, tính `class_weights` cho Weighted CrossEntropy và/hoặc `WeightedRandomSampler`, `seed=42`).
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Chạy smoke test load 1 batch từ `train`, `val`, `test` với kích thước `64×64` và `224×224`, kiểm tra tensor shape, range giá trị, nhãn thuộc `[0, 51]` và không áp dụng augmentation lên `val`/`test`.

- [ ] **P3.2a — Xây dựng khung huấn luyện DL & huấn luyện `Custom CNN`**
  - **Người phụ trách:** `PeterWeeee` (Nguyễn Trí Thái)
  - **Đầu vào (Input):** `src/dataset.py` (`P3.1`).
  - **Đầu ra (Output):** `src/models.py` (định nghĩa `CustomCNN`, `MobileNetV2`, `ResNet18`), `src/train_dl.py` (hỗ trợ CLI flags `--model`, `--preprocess-level`, `--epochs`, `--batch-size`, `--lr`, lưu best checkpoint theo Val Macro F1 và lịch sử loss/acc `.json`), trọng số cục bộ `models/custom_cnn_best.pth` (gitignored), log kết quả `EXP-002` vào `docs/EXPERIMENTS.md`.
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Hoàn thiện `src/models.py` & `src/train_dl.py` dùng chung cho cả 3 kiến trúc (`CustomCNN`, `MobileNetV2`, `ResNet18`).
    2. Huấn luyện hoàn tất `Custom CNN`, lưu lịch sử `loss/accuracy` từng epoch và cập nhật đầy đủ siêu tham số + chỉ số thực tế vào `docs/EXPERIMENTS.md`.

- [ ] **P3.2b — Huấn luyện, tinh chỉnh & tối ưu tốc độ suy luận `MobileNetV2` (Transfer Learning)**
  - **Người phụ trách:** `Lypfy` (Nguyễn Thành Thắng)
  - **Đầu vào (Input):** `src/dataset.py` (`P3.1`), `src/models.py` & `src/train_dl.py` (`P3.2a`).
  - **Đầu ra (Output):** Trọng số cục bộ `models/mobilenetv2_best.pth` (gitignored), lịch sử huấn luyện `loss/accuracy` từng epoch, benchmark độ trễ suy luận (`ms/ảnh` trên CPU cho Web Demo & Camera giả lập), log kết quả `EXP-003` vào `docs/EXPERIMENTS.md`.
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Huấn luyện hoàn tất `MobileNetV2` (Transfer Learning), lưu checkpoint tốt nhất theo Val Macro F1 và lịch sử huấn luyện `.json`.
    2. Đo tốc độ suy luận thực tế và cập nhật đầy đủ siêu tham số + chỉ số vào `docs/EXPERIMENTS.md`.

- [ ] **P3.3 — Huấn luyện đối chứng `ResNet18` & Thí nghiệm Ablation so sánh tiền xử lý (Mức 0 → Mức 3)**
  - **Người phụ trách:** `Blayy23` (Nguyễn Tất Độ)
  - **Đầu vào (Input):** `src/train_dl.py` & `src/models.py` (`P3.2a`).
  - **Đầu ra (Output):** Trọng số cục bộ `models/resnet18_best.pth` và các checkpoint ablation (gitignored), lịch sử huấn luyện từng lần chạy, bảng kết quả ablation Mức 0 (Raw Resize) vs Mức 1 (+Denoise) vs Mức 2 (+CLAHE) vs Mức 3 (+Denoise+CLAHE+Safe Aug) ghi đầy đủ vào `docs/EXPERIMENTS.md`.
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Hoàn tất chạy thực tế tối thiểu 4 cấu hình tiền xử lý trên cùng một kiến trúc cố định (cùng seed & split) + 1 lần chạy `ResNet18`.
    2. Mọi số liệu đều được ghi đầy đủ vào `docs/EXPERIMENTS.md` với ID thí nghiệm rõ ràng, không thiếu trường bắt buộc.

---

## Phase 4: Đánh giá Khoa học, Trực quan hóa, Phân tích Lỗi & Inference Engine

- [ ] **P4.1 — Xây dựng script đánh giá chuẩn hóa & đo tốc độ suy luận (`ms/ảnh`)**
  - **Người phụ trách:** `Blayy23` (Nguyễn Tất Độ)
  - **Đầu vào (Input):** Các mô hình đã huấn luyện ở Phase 2 & Phase 3 (`HOG+SVM`, `Custom CNN`, `MobileNetV2`, `ResNet18`) và tập `test`.
  - **Đầu ra (Output):** `src/evaluate.py`, bảng tổng hợp kết quả `docs/figures/model_comparison.csv` và `docs/figures/preprocessing_ablation.csv`.
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Chạy `src/evaluate.py` cho tất cả các mô hình trên cùng tập `test`, xuất chính xác `Accuracy`, `Macro/Weighted Precision`, `Recall`, `F1-score` và thời gian suy luận trung bình (`ms/ảnh`).
    2. Đối khớp 100% số liệu giữa CSV đầu ra và bảng trong `docs/EXPERIMENTS.md`.

- [ ] **P4.2 — Xuất biểu đồ huấn luyện (`loss`/`accuracy`) & Ma trận nhầm lẫn (`Confusion Matrix`)**
  - **Người phụ trách:** `Blayy23` (Nguyễn Tất Độ)
  - **Đầu vào (Input):** File lịch sử huấn luyện từ Phase 3 và dự đoán tập `test` từ `P4.1`.
  - **Đầu ra (Output):** `src/visualize_results.py`, biểu đồ `docs/figures/fig5_1_loss_accuracy_curves.png`, ma trận nhầm lẫn `docs/figures/fig5_2_confusion_matrix.png` (toàn bộ 52 lớp và/hoặc nhóm lớp nhầm lẫn nhiều nhất).
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Biểu đồ sắc nét (≥ 300 DPI hoặc rõ chữ khi chèn vào Word), có đầy đủ tiêu đề, nhãn trục, chú giải tiếng Việt/Anh nhất quán.

- [ ] **P4.3 — Minh họa ảnh đúng/sai (Trước & Sau xử lý) & Viết Phân tích lỗi khoa học**
  - **Người phụ trách:** `Blayy23` (Nguyễn Tất Độ)
  - **Đầu vào (Input):** Kết quả dự đoán tập `test` từ `P4.1`.
  - **Đầu ra (Output):** Ảnh minh họa bộ 3 song song (`Ảnh gốc → Sau tiền xử lý → Dự đoán đúng & sai kèm confidence`) tại `docs/figures/fig5_3_correct_vs_wrong_predictions.png`, báo cáo phân tích lỗi chi tiết `docs/ERROR_ANALYSIS.md` (trả lời đủ 4 câu hỏi bắt buộc: vì sao tốt/xấu, lỗi thường gặp, hạn chế dataset, hướng cải thiện).
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Có tối thiểu 6 ví dụ dự đoán đúng và 6 ví dụ dự đoán sai thực tế kèm nhãn thật, nhãn dự đoán và confidence score.
    2. `docs/ERROR_ANALYSIS.md` phân tích cụ thể theo số liệu thực tế (nhóm biển tốc độ, lớp hiếm, ảnh mờ/ngược sáng/khuất).

- [ ] **P4.4 — Đóng gói Inference Engine & Từ điển ánh xạ 52 lớp QCVN**
  - **Người phụ trách:** `Lypfy` (Nguyễn Thành Thắng)
  - **Đầu vào (Input):** Trọng số mô hình tốt nhất từ Phase 3 (`models/`), `src/preprocessing.py`, 3 file từ điển `classes*.txt` (được xuất thành tệp nhẹ `src/class_mapping.json` không phụ thuộc `data/raw/`).
  - **Đầu ra (Output):** `src/class_mapping.json` (52 lớp: `class_id`, mã QCVN, tên Việt, tên Anh, nhóm biển báo P/W/R/I/S), `src/inference.py` (nhận ảnh RGB → chạy tiền xử lý trả về cả ảnh trung gian + Top-K dự đoán).
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Chạy kiểm thử CLI `python src/inference.py --image web/sample_images/<sample>.jpg` trả về đúng mã biển, tên tiếng Việt, nhóm biển và Top-5 xác suất tổng = 100%, không cần truy cập `data/raw/`.

---

## Phase 5: Web Demo Upload Ảnh & Camera Xe Máy / Xe Hơi Giả Lập

- [ ] **P5.1 — Xây dựng Web Demo Chế độ 1: Upload Ảnh Biển báo (Core App)**
  - **Người phụ trách:** `Lypfy` (Nguyễn Thành Thắng)
  - **Đầu vào (Input):** `src/inference.py` (`P4.4`), `src/preprocessing.py` (`P2.1`), `web/sample_images/` (`P1.4`).
  - **Đầu ra (Output):** `web/app.py` (Streamlit — hoặc FastAPI + UI, chốt cụ thể khi bắt đầu Phase 5).
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Chạy ứng dụng web cục bộ không lỗi; người dùng upload được ảnh `.jpg`/`.png` hoặc chọn ảnh mẫu có sẵn.
    2. Cho phép bật/tắt các bước tiền xử lý (Denoise, CLAHE, HSV Mask, Canny) và hiển thị song song Ảnh gốc ↔ Ảnh sau xử lý ↔ Nhãn tiếng Việt, mã QCVN, nhóm biển báo, biểu đồ Top-3/Top-5 confidence.

- [ ] **P5.2 — Xây dựng Module Khoanh vùng Ứng viên ROI bằng DIP cổ điển (HSV + Morphology + Canny + Temporal Smoothing)**
  - **Người phụ trách:** `PeterWeeee` (Nguyễn Trí Thái)
  - **Đầu vào (Input):** Ảnh đường phố toàn cảnh `960×540` từ `data/raw/` / `web/sample_images/`, thuật toán phân đoạn màu HSV (đỏ/xanh/vàng), phép toán hình thái học (Opening/Closing) và phát hiện biên Canny/Contours.
  - **Đầu ra (Output):** `src/roi_detector.py` (đầu vào khung hình đường phố → danh sách `(bbox, crop_img)` ứng viên biển báo, kèm ngưỡng diện tích, tỷ lệ khung hình & bộ làm mượt khung hình `Temporal Smoothing`), hình minh họa `docs/figures/fig2_1_color_spaces.png` và `docs/figures/fig2_3_canny_morphology.png`.
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Chạy kiểm thử trên tập ảnh toàn cảnh `960×540` khoanh được vùng biển báo và truyền trực tiếp sang `src/inference.py` không lỗi; có đo thử `IoU` hoặc tỷ lệ phát hiện ứng viên trên tập mẫu để đưa vào báo cáo.
    2. Xuất đầy đủ hình minh họa chuyển đổi không gian màu HSV (`fig2_1_color_spaces.png`) và Canny + Morphology (`fig2_3_canny_morphology.png`).

- [ ] **P5.3 — Xây dựng Chế độ 2: Camera Xe máy / Xe hơi Giả lập (Extension)**
  - **Người phụ trách:** `Lypfy` (Nguyễn Thành Thắng)
  - **Đầu vào (Input):** `src/roi_detector.py` (`P5.2` của `PeterWeeee`), `src/inference.py` (`P4.4`), `web/app.py` (`P5.1`).
  - **Đầu ra (Output):** Tab/Chế độ **Camera xe máy / xe hơi giả lập** tích hợp trong `web/app.py` (hỗ trợ upload video `.mp4` hoặc phát chuỗi ảnh đường phố mẫu liên tiếp + tùy chọn webcam), có vẽ bounding box, nhãn tiếng Việt, thanh cảnh báo (ví dụ *"Cảnh báo: Cấm rẽ trái (96.4%)"*), hiển thị FPS thực tế và bộ làm mượt khung hình (`Temporal Smoothing`).
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Chạy giả lập mượt trên chuỗi ảnh/video mẫu, hiển thị trực tiếp FPS, bounding box và cảnh báo biển báo theo từng khung hình mà không crash.

- [ ] **P5.4 — Kiểm thử đầu-cuối Web Demo, chụp ảnh giao diện & cập nhật hướng dẫn chạy**
  - **Người phụ trách:** `Lypfy` (Nguyễn Thành Thắng)
  - **Đầu vào (Input):** Ứng dụng hoàn chỉnh từ `P5.1`–`P5.3`.
  - **Đầu ra (Output):** Ảnh chụp màn hình giao diện `docs/figures/fig6_1_web_upload_demo.png` & `docs/figures/fig6_2_simulated_dashcam_demo.png`, bảng kịch bản kiểm thử chức năng, cập nhật lệnh chạy chính xác vào `README.md`.
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Toàn bộ test case chức năng (upload ảnh hợp lệ, ảnh tối/mờ, bật/tắt CLAHE, chạy camera giả lập) đều PASS.
    2. Ảnh chụp rõ nét sẵn sàng đưa vào Chương 6 báo cáo.

---

## Phase 6: Tổng hợp Số liệu, Hình ảnh & Hoàn thiện Báo cáo Khoa học (≥ 40 trang, Chuẩn IEEE)

- [ ] **P6.1 — Soạn thảo phần báo cáo của `PeterWeeee` (Ch. 2.3, Ch. 3, Ch. 4 phần `Custom CNN` / ROI Detector & Pseudo-code)**
  - **Người phụ trách:** `PeterWeeee` (Nguyễn Trí Thái)
  - **Đầu vào (Input):** Kết quả Phase 1, `P3.1–P3.2a`, `P5.2`, hình ảnh trong `docs/figures/`, đề cương `docs/Nhom08_DeCuong_TieuLuan.md`.
  - **Đầu ra (Output):** Bản thảo các chương phụ trách (~13–14 trang), đầy đủ lý thuyết phân đoạn HSV/Hình thái học/Canny (Ch. 2.3), thống kê phân bố 52 lớp & Crop ROI (Ch. 3), kiến trúc `Custom CNN` + thuật toán ROI Detector + Temporal Smoothing & Pseudo-code (Ch. 4).
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Đủ toàn bộ mục con theo đề cương, mọi số liệu dataset/siêu tham số khớp 100% với kết quả chạy thực tế.

- [ ] **P6.2 — Soạn thảo phần báo cáo của `Blayy23` (Ch. 2.4, Ch. 4 `HOG+SVM` & `ResNet18`, Toàn bộ Ch. 5 Thí nghiệm & Phân tích lỗi)**
  - **Người phụ trách:** `Blayy23` (Nguyễn Tất Độ)
  - **Đầu vào (Input):** `docs/EXPERIMENTS.md`, `docs/ERROR_ANALYSIS.md`, biểu đồ & bảng từ Phase 4.
  - **Đầu ra (Output):** Bản thảo các chương phụ trách (~14 trang), đầy đủ lý thuyết HOG/SVM/CNN-ResNet (Ch. 2.4), thiết kế `HOG+SVM` & `ResNet18` + bảng siêu tham số (Ch. 4), toàn bộ Ch. 5 (bảng Ablation tiền xử lý, so sánh 4 mô hình, biểu đồ `loss`/`accuracy`, Confusion Matrix, minh họa đúng/sai và trả lời đủ 4 ý phân tích lỗi bắt buộc).
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Mọi con số trong Chương 5 khớp tuyệt đối với `docs/EXPERIMENTS.md`, không có ô nào còn `*[Kết quả TN]*`.

- [ ] **P6.3 — Soạn thảo phần báo cáo của `Lypfy` (Mở đầu, Ch. 1, Ch. 2.1–2.2, Ch. 3 Safe Aug, Ch. 4 DIP/`MobileNetV2`, Ch. 6–8 & Phụ lục)**
  - **Người phụ trách:** `Lypfy` (Nguyễn Thành Thắng)
  - **Đầu vào (Input):** Kết quả `P2.1–P2.2`, `P3.2b`, ảnh chụp & kiểm thử Web Demo (`P5.4`), bảng phân công `docs/TEAM_SPLIT.md`, danh mục tài liệu tham khảo IEEE.
  - **Đầu ra (Output):** Bản thảo các phần phụ trách (~13–14 trang) gồm Mở đầu, Ch. 1, Ch. 2.1–2.2 (Không gian màu, lọc nhiễu, Lab-CLAHE), Ch. 3 phần Safe Augmentation, Ch. 4 (Pipeline DIP nâng cao & `MobileNetV2`), Ch. 6 (Web Demo + Camera giả lập), Ch. 7 (Kết luận), Ch. 8 (IEEE) & Phụ lục.
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Chương 6 có ảnh chụp thật cả 2 chế độ (Upload + Camera giả lập); Chương 8 trích dẫn đúng chuẩn IEEE và khớp với mọi trích dẫn `[1]..[n]` trong thân bài.

- [ ] **P6.4 — Ghép báo cáo hoàn chỉnh (`.docx` / `.pdf`) & Nghiệm thu tiêu chuẩn nộp bài**
  - **Người phụ trách:** Đồng phụ trách `PeterWeeee` (Nguyễn Trí Thái — chuẩn hóa định dạng kỹ thuật/hình/bảng) & `Lypfy` (Nguyễn Thành Thắng — mục lục/IEEE/phụ lục) — *phối hợp review cùng `Blayy23`*
  - **Đầu vào (Input):** Toàn bộ 8 chương từ `P6.1`, `P6.2`, `P6.3`.
  - **Đầu ra (Output):** Tệp báo cáo cuối cùng (định dạng chuẩn trường theo mẫu môn học) và bản kiểm tra nghiệm thu.
  - **Tiêu chí hoàn thành (Definition of Done):**
    1. Đủ đúng **8 chương bắt buộc**, tổng số trang nội dung chính **≥ 40 trang** (không tính phụ lục).
    2. Có đầy đủ hình minh họa quá trình xử lý ảnh, pseudo-code, bảng so sánh tiền xử lý & mô hình, biểu đồ `loss`/`accuracy`, Confusion Matrix và trích dẫn IEEE chuẩn (không copy không nguồn).
    3. Canh lề, font chữ, đánh số bảng/hình/mục lục tự động thống nhất toàn văn bản.
