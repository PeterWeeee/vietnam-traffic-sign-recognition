# Nhật ký Bàn giao Dự án (`PROGRESS.md`)

> Tệp này được **bắt buộc cập nhật vào cuối mỗi phiên làm việc** theo quy trình `Plan → Execute → Verify → Handoff` trong [`AGENTS.md`](../AGENTS.md). Mọi AI Agent ở phiên chat mới đọc tệp này đầu tiên (ngay sau `AGENTS.md`) để tiếp nối công việc liền mạch.

---

## 1. Trạng thái Hiện tại (Current Status)

- **Ngày cập nhật gần nhất:** `2026-12-20`
- **Giai đoạn hiện tại:** `Phase 0 — Khởi tạo Bộ khung Quản lý & Workflow` (**Hoàn thành**) → Chuẩn bị bước sang **`Phase 1 — Chuẩn bị Dữ liệu (P1.1)`**.
- **Tổng tiến độ Checklist (`docs/PLAN.md`):** `0 / 22` task kỹ thuật & báo cáo đã hoàn thành (chưa bắt đầu viết code huấn luyện hay web demo theo đúng phạm vi phiên khởi tạo).
- **Trạng thái kho mã nguồn (Git):**
  - Nhánh hiện tại: `main` (commit gốc `95306b9 initialize vietnam-traffic-sign-recognition repository`).
  - Đã có sẵn các tệp nền tảng: `README.md`, `.gitignore`, `requirements.txt`, `data/README.md`, `docs/YeuCau_DoAn_XuLyAnh.md`, `docs/Nhom08_DeCuong_TieuLuan.md`.
  - **Vừa tạo trong phiên này (5 tệp quản lý):**
    - `AGENTS.md`
    - `docs/PLAN.md`
    - `docs/TEAM_SPLIT.md`
    - `docs/PROGRESS.md`
    - `docs/EXPERIMENTS.md`

---

## 2. Các Quyết định Kỹ thuật & Quản lý Đã Chốt (Locked Decisions)

1. **Nguồn chân lý (Single Source of Truth):** `docs/YeuCau_DoAn_XuLyAnh.md` (5 trụ cột chấm điểm) và `docs/Nhom08_DeCuong_TieuLuan.md` (đề cương 8 chương, tối thiểu 40 trang, trích dẫn chuẩn IEEE).
2. **Nhân sự Nhóm 08 (3 thành viên, phân công đồng đều 33.3% mỗi người):**
   - `PeterWeeee` (Nguyễn Trí Thái — `24110330`): Data Engineering, DIP Preprocessing, Safe Augmentation, Custom CNN & MobileNetV2.
   - `Blayy23` (Nguyễn Tất Độ — `24110200`): Data Validation, Classical HOG+SVM, Ablation DIP & ResNet18, Evaluation & Error Analysis.
   - `Lypfy` (Nguyễn Thành Thắng — `24110332`): Inference Engine, ROI Detector, Web Demo Upload + Camera xe máy/xe hơi giả lập, Tổng hợp Báo cáo.
3. **Bảo mật Git Commit:** Sử dụng GitHub Username + GitHub Noreply Email (`<username>@users.noreply.github.com`), tuyệt đối không dùng Gmail cá nhân.
4. **Luật đặc thù bài toán biển báo:**
   - **Cấm dùng Horizontal Flip** trong Data Augmentation.
   - Chia tập `train / val` từ `train_files.txt` (`2.552` ảnh) **theo `image_id` trước khi crop ROI** để chống data leakage; giữ nguyên `test_files.txt` (`639` ảnh) làm tập Test độc lập.
   - Không commit `data/raw/`, `data/processed/` và file trọng số nặng trong `models/`.
   - Mọi số liệu đánh giá trong `docs/EXPERIMENTS.md` và báo cáo phải lấy từ kết quả chạy thực tế.

---

## 3. Vấn đề / Lưu ý Hiện có (Open Issues & Notes)

- **Dữ liệu cục bộ (`data/raw/`):** Chưa giải nén `archive` vào `data/raw/` trong phiên này — đây là điều kiện tiên quyết của `P1.1`.
- **Môi trường Python (`.venv`):** Chưa kiểm tra cài đặt các thư viện trong `requirements.txt` và chưa kiểm tra máy hiện tại có GPU CUDA hay chạy CPU (cần ghi nhận khi bước vào Phase 1 / Phase 3).
- **GitHub Noreply Email có ID:** Đã cập nhật chính thức cho `PeterWeeee` (`204446363+PeterWeeee@users.noreply.github.com`). Hai thành viên `Blayy23` và `Lypfy` cần bổ sung mã `<id>+` tương ứng vào `docs/TEAM_SPLIT.md` trước khi thực hiện commit đầu tiên để GitHub tính đóng góp chính xác.

---

## 4. Bước Tiếp Theo Cần Làm Ngay (Next Actions)

- **Mục tiêu phiên kế tiếp:** Triển khai **Phase 1 (`P1.1` → `P1.3`)** — Người phụ trách: **`PeterWeeee`**.
  1. Giải nén tệp `archive` vào `data/raw/` và chạy `src/data/verify_raw.py` (`P1.1`).
  2. Chạy EDA thống kê 52 lớp, xuất biểu đồ phân bố lớp & ảnh mẫu vào `docs/figures/` (`P1.2`).
  3. Viết và chạy `src/data/prepare_roi.py` để crop ROI từ nhãn YOLO và chia `train / val / test` chống data leakage theo `image_id` (`P1.3`).

### Prompt gợi ý để dán vào Phiên Chat Tiếp Theo

```text
Hãy đọc AGENTS.md, docs/PROGRESS.md, docs/PLAN.md và docs/TEAM_SPLIT.md.
Phiên này thực hiện Phase 1 (P1.1, P1.2, P1.3) với người phụ trách là PeterWeeee:
1. Kiểm tra dữ liệu trong data/raw/ (nếu chưa có, hướng dẫn tôi đặt/giải nén file archive đúng vị trí) và viết script src/data/verify_raw.py.
2. Viết và chạy script EDA 52 lớp (src/data/eda.py), xuất bảng thống kê và biểu đồ phân bố vào docs/figures/.
3. Viết và chạy script crop ROI từ nhãn YOLO và chia tập train/val/test chống data leakage theo image_id (src/data/prepare_roi.py).
Nhớ kiểm chứng chạy thực tế đầy đủ trước khi tick [x] trong docs/PLAN.md và cập nhật docs/PROGRESS.md ở cuối phiên.
```
