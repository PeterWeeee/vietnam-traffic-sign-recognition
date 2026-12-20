# Sổ Theo dõi Thí nghiệm (`EXPERIMENTS.md`)

> Bảng theo dõi thí nghiệm chuẩn khoa học phục vụ trực tiếp **Chương 5 (Thí nghiệm – Kết quả – So sánh)** của báo cáo đồ án.
>
> **Quy tắc bắt buộc (theo [`AGENTS.md`](../AGENTS.md)):**
> 1. **Tuyệt đối không tự ước lượng hay điền số giả định.** Chỉ thêm hoặc điền số liệu sau khi đã chạy huấn luyện & đánh giá thực tế trên tập `test` (hoặc `val` nếu ghi rõ).
> 2. Mỗi lần chạy thí nghiệm mang một mã định danh duy nhất (`EXP-001`, `EXP-002`, ...) và cố định `seed=42` cùng một bộ chia `train / val / test` từ `P1.3`.
> 3. Không commit file trọng số nặng trong `models/` lên Git — chỉ ghi đường dẫn file cục bộ tương ứng vào bảng này.

---

## 1. Thông tin Môi trường Thực nghiệm

| Thành phần | Cấu hình ghi nhận thực tế |
| :--- | :--- |
| **Hệ điều hành** | *[Cập nhật khi chạy thí nghiệm đầu tiên]* |
| **CPU / RAM** | *[Cập nhật khi chạy thí nghiệm đầu tiên]* |
| **GPU / CUDA** | *[Cập nhật khi chạy thí nghiệm đầu tiên — ví dụ RTX / Colab T4 / CPU-only]* |
| **Python & PyTorch** | *[Cập nhật từ `python --version`, `torch.__version__`]* |
| **OpenCV / Scikit-learn** | *[Cập nhật từ `cv2.__version__`, `sklearn.__version__`]* |
| **Random Seed chuẩn** | `42` |

---

## 2. Bảng Tổng hợp Các Lần Chạy Thí nghiệm (Experiment Log)

> **Quy ước mức tiền xử lý (Preprocessing Levels) cho thí nghiệm Ablation:**
> - **Mức 0 (`L0`):** Chỉ `Resize + Normalize` (Baseline thô).
> - **Mức 1 (`L1`):** `L0` + Khử nhiễu (`Gaussian` hoặc `Median Filter`).
> - **Mức 2 (`L2`):** `L0` + Tăng cường tương phản cục bộ (`CLAHE` trên kênh `L` của `CIE Lab`).
> - **Mức 3 (`L3`):** `L0` + Khử nhiễu + `CLAHE` + **Safe Augmentation** (Xoay nhỏ, Brightness/Contrast, Motion Blur, Noise — **KHÔNG Horizontal Flip**).

| ID Thí nghiệm | Ngày | Người chạy | Mô hình | Tiền xử lý & Augmentation | Siêu tham số chính (Input, Epochs, BS, Opt, LR, Loss) | Accuracy (%) | Macro P / R / F1 (%) | Weighted P / R / F1 (%) | Latency (ms/ảnh) | Đường dẫn trọng số (`models/`) | Đường dẫn biểu đồ / hình ảnh đã xuất | Ghi chú phân tích |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| `EXP-001` *(Planned)* | `TBD` | `Blayy23` | `HOG + HSV Hist + SVM` | `L2` (Denoise + CLAHE, no aug) | `64×64`, RBF Kernel (`C`, `gamma` GridSearch) | `TBD` | `TBD` | `TBD` | `TBD` | `models/hog_svm_baseline.joblib` | `docs/figures/fig2_4_hog_visualization.png` | Classical Baseline đối chứng |
| `EXP-002` *(Planned)* | `TBD` | `PeterWeeee` | `Custom CNN` | `L3` (Denoise + CLAHE + Safe Aug) | `64×64`, `40–50 ep`, `BS=64`, `AdamW`, `lr=1e-3`, Weighted CE | `TBD` | `TBD` | `TBD` | `TBD` | `models/custom_cnn_best.pth` | `docs/figures/fig5_1_loss_accuracy_curves.png` | Mạng CNN tự thiết kế nhẹ |
| `EXP-003` *(Planned)* | `TBD` | `PeterWeeee` | `MobileNetV2` | `L3` (Denoise + CLAHE + Safe Aug) | `224×224`, `25–35 ep`, `BS=32`, `AdamW`, `lr=3e-4`, Weighted CE + LS | `TBD` | `TBD` | `TBD` | `TBD` | `models/mobilenetv2_best.pth` | `docs/figures/fig5_1_loss_accuracy_curves.png` | Ứng viên chính cho Web Demo & Camera giả lập |
| `EXP-004` *(Planned)* | `TBD` | `Blayy23` | `ResNet18` | `L3` (Denoise + CLAHE + Safe Aug) | `224×224`, `25–35 ep`, `BS=32`, `AdamW`, `lr=3e-4`, Weighted CE | `TBD` | `TBD` | `TBD` | `TBD` | `models/resnet18_best.pth` | `docs/figures/fig5_2_confusion_matrix.png` | Mô hình đối trọng độ sâu cao hơn |
| `EXP-005` *(Planned)* | `TBD` | `Blayy23` | *Ablation (`MobileNetV2` / `CNN`)* | `L0` (Resize + Normalize only) | Giữ nguyên siêu tham số với mô hình gốc | `TBD` | `TBD` | `TBD` | `TBD` | `models/ablation_L0.pth` | `docs/figures/preprocessing_ablation.csv` | So sánh tiền xử lý Mức 0 |
| `EXP-006` *(Planned)* | `TBD` | `Blayy23` | *Ablation (`MobileNetV2` / `CNN`)* | `L1` (`L0` + Denoise) | Giữ nguyên siêu tham số với mô hình gốc | `TBD` | `TBD` | `TBD` | `TBD` | `models/ablation_L1.pth` | `docs/figures/preprocessing_ablation.csv` | So sánh tiền xử lý Mức 1 |
| `EXP-007` *(Planned)* | `TBD` | `Blayy23` | *Ablation (`MobileNetV2` / `CNN`)* | `L2` (`L0` + CLAHE Lab) | Giữ nguyên siêu tham số với mô hình gốc | `TBD` | `TBD` | `TBD` | `TBD` | `models/ablation_L2.pth` | `docs/figures/preprocessing_ablation.csv` | So sánh tiền xử lý Mức 2 |

---

## 3. Ghi chú Chi tiết Từng Thí nghiệm (Run Notes)

*(Mỗi khi hoàn tất một mã `EXP-xxx`, thêm một mục ngắn bên dưới ghi lệnh chạy chính xác, đường dẫn file log/JSON và nhận xét nổi bật để dễ tổng hợp vào Chương 5 báo cáo.)*

- **Chưa có lần chạy thực nghiệm nào được thực thi.** *(Sẽ bắt đầu từ `EXP-001` ở Phase 2).*
