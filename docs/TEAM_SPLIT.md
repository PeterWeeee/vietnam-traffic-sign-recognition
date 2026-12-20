# Phân công Công việc Nhóm 08 (`TEAM_SPLIT.md`)

> Phân công đồng đều (**33.3% / thành viên**) giữa **3 thành viên Nhóm 08** cho cả hai mảng: **Kỹ thuật (Data / DIP / Classical ML / Deep Learning / Evaluation / Web Demo & Camera giả lập)** và **Viết Báo cáo Khoa học (8 chương, tối thiểu 40 trang, trích dẫn chuẩn IEEE)**.
> Mọi Task ID dưới đây ánh xạ 1–1 với [`docs/PLAN.md`](PLAN.md).

---

## 1. Bảng Phân công Thành viên Nhóm 08

> **Nguyên tắc cân bằng (cập nhật `2026-12-20`):** Mỗi thành viên đều làm chủ đủ 3 trụ cột — **(1) 1 nhánh thuật toán Xử lý ảnh số (DIP) độc lập**, **(2) 1–2 mô hình Học máy / Học sâu (ML/DL)**, và **(3) 1 mảng Hệ thống / Đánh giá / Báo cáo** gắn trực tiếp với thuật toán mình triển khai.

| Thành viên | Họ và Tên (MSSV) | GitHub Username | GitHub Noreply Email | Vai trò chính | Các Task phụ trách trong `PLAN.md` | Phần Báo cáo phụ trách (~40+ trang) | Tỉ lệ đóng góp |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **Member 1** | Nguyễn Trí Thái (`24110330`) | `PeterWeeee` | `204446363+PeterWeeee@users.noreply.github.com` | **Data Engineering, DIP Phân đoạn/Hình học (HSV+Morphology+Canny ROI Detector) & Deep Learning (`Custom CNN`)** | `P1.1`, `P1.2`, `P1.3`, `P3.1`, `P3.2a`, `P5.2`, `P6.1` *(+ đồng phụ trách `P6.4`)* | **Chương 2** (2.3: Phân đoạn màu HSV, Hình thái học, Canny), **Chương 3** (Dataset 52 lớp, Crop ROI chống leak), **Chương 4** (`Custom CNN`, thuật toán khoanh vùng ROI & Temporal Smoothing, Pseudo-code) *(~13–14 trang + hỗ trợ chuẩn hóa định dạng Word)* | **33.3%** |
| **Member 2** | Nguyễn Tất Độ (`24110200`) | `Blayy23` | `203657166+Blayy23@users.noreply.github.com` | **DIP Đặc trưng cổ điển (`HOG+HSV`), Classical ML (`SVM`), `ResNet18` + Ablation DIP & Đánh giá Khoa học** | `P1.4`, `P2.3`, `P3.3`, `P4.1`, `P4.2`, `P4.3`, `P6.2` | **Chương 2** (2.4: Trích xuất đặc trưng HOG, SVM & tổng quan CNN/ResNet), **Chương 4** (`HOG+SVM`, `ResNet18`, Bảng siêu tham số), **Chương 5** (Toàn bộ Thí nghiệm, Ablation DIP, So sánh 4 mô hình, Confusion Matrix & Phân tích lỗi) *(~14 trang)* | **33.3%** |
| **Member 3** | Nguyễn Thành Thắng (`24110332`) | `Lypfy` | `211323484+Lypfy@users.noreply.github.com` | **DIP Nâng cao chất lượng ảnh (Denoise/CLAHE/Safe Aug), Transfer Learning (`MobileNetV2`), Inference & Web Demo + Camera Giả lập** | `P2.1`, `P2.2`, `P3.2b`, `P4.4`, `P5.1`, `P5.3`, `P5.4`, `P6.3` *(+ đồng phụ trách `P6.4`)* | **Phần mở đầu & Chương 1** (Giới thiệu), **Chương 2** (2.1–2.2: Không gian màu, lọc nhiễu, Lab-CLAHE), **Chương 3** (phần Safe Augmentation), **Chương 4** (Pipeline DIP nâng cao & `MobileNetV2`), **Chương 6, 7, 8** (Web Demo + Camera, Kết luận, IEEE & Phụ lục) *(~13–14 trang + đồng tổng hợp báo cáo)* | **33.3%** |

> **Lưu ý về GitHub Noreply Email:** Nếu thành viên bật chế độ bảo vệ email có ID trên GitHub (*Settings → Emails → Keep my email addresses private*), hãy cập nhật cột **GitHub Noreply Email** ở bảng trên thành `<id>+<username>@users.noreply.github.com` để GitHub tự động liên kết commit với tài khoản cá nhân mà vẫn không lộ Gmail.

---

## 2. Kiểm tra Cân bằng Khối lượng & Chiều sâu Thuật toán

| Hạng mục | `PeterWeeee` (Nguyễn Trí Thái) | `Blayy23` (Nguyễn Tất Độ) | `Lypfy` (Nguyễn Thành Thắng) |
| :--- | :--- | :--- | :--- |
| **Thuật toán DIP lõi** | **Phân đoạn & Hình học ảnh:** Tách màu **HSV** (đỏ/xanh/vàng) + **Morphology** (Opening/Closing) + **Canny Edge / Contours** (ROI Detector) + **Temporal Smoothing** | **Trích xuất đặc trưng cổ điển:** **HOG** (Histogram of Oriented Gradients) + **HSV Color Histogram** | **Nâng cao chất lượng ảnh & Augmentation:** Lọc nhiễu (Gaussian/Median) + cân bằng sáng **Lab-CLAHE** + Gamma Correction + **Safe Augmentation** (không lật ngang) |
| **Mô hình ML / DL** | **`Custom CNN`** (tự thiết kế từ đầu) + chiến lược chống mất cân bằng 52 lớp (`Weighted Loss / Sampler`) | **`HOG + SVM`** (cổ điển) + **`ResNet18`** (Transfer Learning đối chứng) + **Ablation tiền xử lý** (Mức 0 → Mức 3) | **`MobileNetV2`** (Transfer Learning gọn nhẹ, tối ưu tốc độ suy luận `ms/ảnh` phục vụ Web & Camera giả lập) |
| **Dữ liệu / Hệ thống / Demo** | EDA 52 lớp & Crop ROI chống leak (`P1.1–P1.3`), PyTorch Dataset & khung train chung (`src/dataset.py`, `src/train_dl.py`), Module `src/roi_detector.py` | Kiểm định chất lượng ROI & bộ ảnh mẫu (`P1.4`), Evaluation Suite, Confusion Matrix & Error Analysis (`P4.1–P4.3`) | Đóng gói bộ ánh xạ 52 lớp QCVN & `src/inference.py` (`P4.4`), Web Demo Upload (bật/tắt Denoise/CLAHE trực tiếp) + Chế độ Camera giả lập (`P5.1`, `P5.3`, `P5.4`) |
| **Báo cáo (≥ 40 trang)** | ~13–14 trang (Ch. 2.3, Ch. 3, Ch. 4 `Custom CNN` + ROI + Pseudo-code) + đồng phụ trách format kỹ thuật (`P6.4`) | ~14 trang (Ch. 2.4, Ch. 4 `HOG+SVM`/`ResNet18`, Toàn bộ Ch. 5) | ~13–14 trang (Mở đầu, Ch. 1, Ch. 2.1–2.2, Ch. 3 Safe Aug, Ch. 4 DIP/`MobileNetV2`, Ch. 6–8, Phụ lục) + đồng phụ trách tổng hợp (`P6.4`) |

---

## 3. Hướng dẫn Đổi `git config` Trước Khi Commit

Khi làm việc trên cùng một máy tính hoặc dùng AI Agent hỗ trợ commit thay theo từng Task, **luôn đổi `user.name` và `user.email` cục bộ (local repo)** sang đúng thành viên phụ trách Task đó. **Không dùng `--global` và không dùng Gmail cá nhân.**

### Cách 1: Cấu hình cục bộ trong repo (khuyến nghị khi làm nhiều commit liên tiếp)

**Chuyển sang `PeterWeeee` (Nguyễn Trí Thái):**
```powershell
git config user.name "PeterWeeee"
git config user.email "204446363+PeterWeeee@users.noreply.github.com"
```

**Chuyển sang `Blayy23` (Nguyễn Tất Độ):**
```powershell
git config user.name "Blayy23"
git config user.email "203657166+Blayy23@users.noreply.github.com"
```

**Chuyển sang `Lypfy` (Nguyễn Thành Thắng):**
```powershell
git config user.name "Lypfy"
git config user.email "211323484+Lypfy@users.noreply.github.com"
```

**Kiểm tra lại định danh đang kích hoạt trước khi commit:**
```powershell
git config --local --list | Select-String "user\."
```

### Cách 2: Chỉ định tác giả cho 1 commit đơn lẻ (`--author`)

```powershell
# Ví dụ commit cho Blayy23:
git commit --author="Blayy23 <203657166+Blayy23@users.noreply.github.com>" -m "feat(eval): export confusion matrix and error analysis [P4.2]"
```

### Checklist trước khi `git push`
1. Chạy `git log -n 3 --format="%h %an <%ae> %s"` để xác nhận tên là GitHub username và email là `@users.noreply.github.com`.
2. Chạy `git status` để chắc chắn không có tệp trong `data/raw/`, `data/processed/` hoặc trọng số nặng `models/*.pt|*.pth|*.h5|*.pkl` bị staged.
