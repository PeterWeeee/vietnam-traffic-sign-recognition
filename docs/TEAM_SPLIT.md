# Phân công Công việc Nhóm 08 (`TEAM_SPLIT.md`)

> Phân công đồng đều (**33.3% / thành viên**) giữa **3 thành viên Nhóm 08** cho cả hai mảng: **Kỹ thuật (Data / DIP / Classical ML / Deep Learning / Evaluation / Web Demo & Camera giả lập)** và **Viết Báo cáo Khoa học (8 chương, tối thiểu 40 trang, trích dẫn chuẩn IEEE)**.
> Mọi Task ID dưới đây ánh xạ 1–1 với [`docs/PLAN.md`](PLAN.md).

---

## 1. Bảng Phân công Thành viên Nhóm 08

| Thành viên | Họ và Tên (MSSV) | GitHub Username | GitHub Noreply Email | Vai trò chính | Các Task phụ trách trong `PLAN.md` | Phần Báo cáo phụ trách (~40+ trang) | Tỉ lệ đóng góp |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **Member 1** | Nguyễn Trí Thái (`24110330`) | `PeterWeeee` | `204446363+PeterWeeee@users.noreply.github.com` | **Data Engineering, Tiền xử lý DIP & Deep Learning (CNN / MobileNetV2)** | `P1.1`, `P1.2`, `P1.3`, `P2.1`, `P2.2`, `P3.1`, `P3.2`, `P6.1` | **Chương 2** (2.1–2.2: Không gian màu, lọc nhiễu, CLAHE), **Chương 3** (Bài toán & Dataset 52 lớp, crop ROI, Augmentation an toàn), **Chương 4** (Pipeline DIP, Kiến trúc CNN/MobileNetV2, Pseudo-code) *(~14–15 trang)* | **33.3%** |
| **Member 2** | Nguyễn Tất Độ (`24110200`) | `Blayy23` | `Blayy23@users.noreply.github.com` | **Classical Baseline (HOG+SVM), Ablation/ResNet18 & Đánh giá Khoa học** | `P1.4`, `P2.3`, `P3.3`, `P4.1`, `P4.2`, `P4.3`, `P6.2` | **Chương 2** (2.3–2.4: Phân đoạn, Hình thái học, Canny, HOG/SVM/CNN), **Chương 4** (Classical HOG+SVM, Bảng siêu tham số), **Chương 5** (Toàn bộ Thí nghiệm, Kết quả, So sánh, Confusion Matrix & Phân tích lỗi) *(~14–15 trang)* | **33.3%** |
| **Member 3** | Nguyễn Thành Thắng (`24110332`) | `Lypfy` | `Lypfy@users.noreply.github.com` | **Inference Engine, Web Demo Upload, Camera Giả lập & Tổng hợp Báo cáo** | `P4.4`, `P5.1`, `P5.2`, `P5.3`, `P5.4`, `P6.3`, `P6.4` | **Phần mở đầu** (Bìa, Tóm tắt, Mục lục, Danh mục), **Chương 1** (Giới thiệu), **Chương 6** (Thiết kế & Demo Web + Camera giả lập), **Chương 7** (Kết luận & Hướng phát triển), **Chương 8** (Tài liệu tham khảo IEEE) & **Phụ lục** *(~13–14 trang + Tổng hợp/Định dạng toàn bài)* | **33.3%** |

> **Lưu ý về GitHub Noreply Email:** Nếu thành viên bật chế độ bảo vệ email có ID trên GitHub (*Settings → Emails → Keep my email addresses private*), hãy cập nhật cột **GitHub Noreply Email** ở bảng trên thành `<id>+<username>@users.noreply.github.com` để GitHub tự động liên kết commit với tài khoản cá nhân mà vẫn không lộ Gmail.

---

## 2. Kiểm tra Cân bằng Khối lượng Công việc

| Hạng mục | `PeterWeeee` (Nguyễn Trí Thái) | `Blayy23` (Nguyễn Tất Độ) | `Lypfy` (Nguyễn Thành Thắng) |
| :--- | :--- | :--- | :--- |
| **Dữ liệu & Tiền xử lý** | EDA 52 lớp, Crop ROI chống leak, Pipeline DIP (Denoise + CLAHE), Safe Augmentation | Kiểm định chất lượng ROI & bộ ảnh mẫu, trích xuất đặc trưng HOG + HSV Histogram | Đóng gói bộ ánh xạ 52 lớp QCVN & module suy luận tích hợp tiền xử lý |
| **Mô hình & Đánh giá** | Dataset/DataLoader chống imbalance, huấn luyện Custom CNN & MobileNetV2 | Huấn luyện HOG+SVM, Ablation tiền xử lý (Mức 0–3) & ResNet18, Evaluation suite & Error Analysis | ROI Detector (HSV+Morphology+Canny) cho khung hình đường phố, Temporal Smoothing |
| **Ứng dụng Demo** | Cung cấp trọng số & hàm tiền xử lý chuẩn cho Web | Cung cấp ảnh đối chiếu & bảng hiệu năng đưa vào trang thông tin mô hình | Xây dựng toàn bộ Web Demo Upload ảnh + Chế độ Camera xe máy/xe hơi giả lập + Kiểm thử |
| **Báo cáo (≥ 40 trang)** | ~14–15 trang (Ch. 2.1–2.2, Ch. 3, Ch. 4 DIP/DL + Pseudo-code) | ~14–15 trang (Ch. 2.3–2.4, Ch. 4 Classical, Toàn bộ Ch. 5) | ~13–14 trang (Mở đầu, Ch. 1, Ch. 6, Ch. 7, Ch. 8 IEEE, Phụ lục) + Biên tập tổng hợp |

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
git config user.email "Blayy23@users.noreply.github.com"
```

**Chuyển sang `Lypfy` (Nguyễn Thành Thắng):**
```powershell
git config user.name "Lypfy"
git config user.email "Lypfy@users.noreply.github.com"
```

**Kiểm tra lại định danh đang kích hoạt trước khi commit:**
```powershell
git config --local --list | Select-String "user\."
```

### Cách 2: Chỉ định tác giả cho 1 commit đơn lẻ (`--author`)

```powershell
# Ví dụ commit cho Blayy23:
git commit --author="Blayy23 <Blayy23@users.noreply.github.com>" -m "feat(eval): export confusion matrix and error analysis [P4.2]"
```

### Checklist trước khi `git push`
1. Chạy `git log -n 3 --format="%h %an <%ae> %s"` để xác nhận tên là GitHub username và email là `@users.noreply.github.com`.
2. Chạy `git status` để chắc chắn không có tệp trong `data/raw/`, `data/processed/` hoặc trọng số nặng `models/*.pt|*.pth|*.h5|*.pkl` bị staged.
