# AGENTS.md — Quy ước & Luật chơi Cố định cho AI Agent

> Tài liệu này là **hiến pháp làm việc** cho mọi AI Agent (và thành viên Nhóm 08) khi thao tác trên kho mã nguồn `vietnam-traffic-sign-recognition`. Mọi phiên chat mới, bất kể dùng model nào, **bắt buộc đọc và tuân thủ tuyệt đối** các quy định dưới đây.

---

## 1. Nguồn Chân Lý (Single Source of Truth)

- **Yêu cầu đồ án chính thức:** [`docs/YeuCau_DoAn_XuLyAnh.md`](docs/YeuCau_DoAn_XuLyAnh.md)
  - Mọi quyết định về dữ liệu, tiền xử lý, mô hình, chỉ số đánh giá, Web Demo, Camera giả lập và báo cáo khoa học (8 chương, tối thiểu 40 trang, trích dẫn chuẩn IEEE) đều phải đối chiếu với tài liệu này.
  - Đề cương chi tiết báo cáo tham chiếu thêm tại [`docs/Nhom08_DeCuong_TieuLuan.md`](docs/Nhom08_DeCuong_TieuLuan.md).
- **Kế hoạch & Checklist triển khai:** [`docs/PLAN.md`](docs/PLAN.md)
- **Phân công nhóm & Quy ước tác giả Git:** [`docs/TEAM_SPLIT.md`](docs/TEAM_SPLIT.md)
- **Trạng thái bàn giao phiên gần nhất:** [`docs/PROGRESS.md`](docs/PROGRESS.md)
- **Sổ theo dõi thí nghiệm:** [`docs/EXPERIMENTS.md`](docs/EXPERIMENTS.md)

---

## 2. Quy trình Bắt đầu Một Phiên Chat Mới (Session Bootstrap)

Trước khi lập kế hoạch hoặc sửa bất kỳ tệp nào, AI Agent **phải đọc theo đúng thứ tự** 4 tệp sau:

1. `AGENTS.md` (tệp này — luật chơi cố định)
2. `docs/PROGRESS.md` (nắm trạng thái mới nhất, quyết định đã chốt, vấn đề tồn đọng và việc cần làm ngay)
3. `docs/PLAN.md` (xem Task ID nào đang mở, Input/Output, Người phụ trách và Definition of Done)
4. `docs/TEAM_SPLIT.md` (xác định đúng thành viên phụ trách Task để cấu hình Git author trước khi commit)

*(Khi cần đối chiếu tiêu chí chấm điểm hoặc ghi kết quả huấn luyện, đọc thêm `docs/YeuCau_DoAn_XuLyAnh.md` và `docs/EXPERIMENTS.md`.)*

---

## 3. Quy ước Kỹ thuật & Cấu trúc Thư mục

| Thư mục / Tệp | Mục đích sử dụng | Quy định Git |
| :--- | :--- | :--- |
| `data/raw/` | Dữ liệu giải nén từ `archive` (Kaggle `maitam/vietnamese-traffic-signs`) | **CẤM commit** (đã có trong `.gitignore`) |
| `data/processed/` | Dữ liệu ROI đã crop, file split `train/val/test`, cache đặc trưng | **CẤM commit** (đã có trong `.gitignore`) |
| `data/README.md` | Hướng dẫn tải & giải nén dataset | Được track trong Git |
| `src/` | Mã nguồn Python mô-đun hóa (xử lý dữ liệu, tiền xử lý DIP, trích xuất đặc trưng, huấn luyện, đánh giá, suy luận, ROI detector) | Được track trong Git |
| `notebooks/` | Notebook EDA, thử nghiệm trực quan hóa, huấn luyện trên GPU/Colab | Được track trong Git (xóa output nặng nếu cần) |
| `models/` | Trọng số mô hình (`.pt`, `.pth`, `.h5`, `.pkl`, `.joblib`, `.onnx`...) | **CẤM commit** file trọng số nặng (đã có trong `.gitignore`) |
| `web/` | Ứng dụng Web Demo (Upload ảnh biển báo + Camera xe máy/xe hơi giả lập) | Được track trong Git |
| `docs/` | Tài liệu quản lý dự án, báo cáo, hình ảnh/biểu đồ chọn lọc đưa vào báo cáo (`docs/figures/`) | Được track trong Git |

### Quy tắc kỹ thuật bắt buộc
- Không hardcode đường dẫn tuyệt đối theo máy cá nhân trong mã nguồn (`src/`, `web/`). Luôn dùng đường dẫn tương đối theo gốc repo (ví dụ `pathlib.Path`) hoặc biến cấu hình/CLI arguments.
- Cố định `random_seed` (mặc định `42`) trong mọi script chia tập dữ liệu và huấn luyện để đảm bảo khả năng tái lập (*reproducibility*).
- Giữ `requirements.txt` đồng bộ khi thêm thư viện mới.

---

## 4. Quy tắc Đặc thù Bài toán Biển báo Giao thông Việt Nam

1. **TUYỆT ĐỐI KHÔNG dùng Horizontal Flip (lật ngang) trong Data Augmentation:**
   - Lật ngang làm đảo ngược ngữ nghĩa biển báo có hướng (ví dụ: `P.123a` *Cấm rẽ trái* ↔ `P.123b` *Cấm rẽ phải*, `W.201a` *Chỗ ngoặt nguy hiểm vòng bên trái* ↔ `W.201b`, `R.302a` *Phải đi vòng sang bên phải*).
   - Chỉ sử dụng các phép tăng cường bảo toàn ngữ nghĩa: xoay góc nhỏ (`±10°–15°`), thay đổi độ sáng/tương phản (`Brightness/Contrast`), làm mờ chuyển động nhẹ (`Motion Blur`), nhiễu Gauss nhẹ (`Gaussian Noise`), dịch chuyển/thu phóng/phối cảnh nhẹ (`Shift/Scale/Perspective`).
2. **Chống rò rỉ dữ liệu (Data Leakage Prevention):**
   - Bộ dữ liệu gốc có `3.216` ảnh đường phố (`960×540`) chứa `8.334` ROI thuộc `52` lớp.
   - Việc tách `train / val` từ `train_files.txt` (`2.552` ảnh) **bắt buộc thực hiện theo `image_id` (mức ảnh gốc) trước khi crop ROI**. Tất cả ROI thuộc cùng một ảnh gốc phải nằm cùng một tập (`train` hoặc `val`).
   - Tập `test_files.txt` (`639` ảnh) chỉ được dùng cho đánh giá cuối cùng (**không** dùng để tune hyperparameter hay fit scaler/augment).
3. **Trung thực tuyệt đối với số liệu thực nghiệm (No Fabricated Metrics):**
   - Mọi số liệu (`Accuracy`, `Macro/Weighted Precision`, `Recall`, `F1-score`, `Latency ms/ảnh`, số lượng mẫu, biểu đồ, Confusion Matrix) ghi trong `docs/EXPERIMENTS.md`, `docs/PROGRESS.md` và báo cáo **bắt buộc lấy từ kết quả chạy thực tế** có log/artifact kiểm chứng.
   - **Cấm tuyệt đối** tự ước lượng, tự điền số giả định hoặc làm tròn sai lệch kết quả. Nếu chưa chạy thí nghiệm, giữ nguyên trạng thái `Pending` hoặc `*[Chưa chạy]*`.

---

## 5. Quy ước Git & Commit cho Nhóm 08

### 5.1. Bảo mật danh tính Git (Không dùng Gmail cá nhân)
- **Bắt buộc** dùng **GitHub Username** cho `user.name` và **GitHub Noreply Email** (`<username>@users.noreply.github.com` hoặc `<id>+<username>@users.noreply.github.com`) cho `user.email`.
- **Cấm** dùng Gmail cá nhân hoặc email trường học cá nhân trong cấu hình commit của repo này.
- Danh sách định danh chính thức của Nhóm 08 (chi tiết xem [`docs/TEAM_SPLIT.md`](docs/TEAM_SPLIT.md)):
  - `PeterWeeee` — `204446363+PeterWeeee@users.noreply.github.com` (Nguyễn Trí Thái)
  - `Blayy23` — `203657166+Blayy23@users.noreply.github.com` (Nguyễn Tất Độ)
  - `Lypfy` — `211323484+Lypfy@users.noreply.github.com` (Nguyễn Thành Thắng)

### 5.2. Đổi người commit cục bộ theo Task phụ trách
Trước khi commit một Task trong `docs/PLAN.md`, kiểm tra cột **Người phụ trách** và thiết lập cục bộ trong repo (chỉ ảnh hưởng repo này, không sửa `--global`):

```powershell
# Ví dụ đổi sang PeterWeeee trước khi commit task của PeterWeeee:
git config user.name "PeterWeeee"
git config user.email "204446363+PeterWeeee@users.noreply.github.com"

# Kiểm tra lại trước khi commit:
git config user.name; git config user.email
```

Hoặc ghi đè trực tiếp trong từng lệnh commit bằng `--author`:

```powershell
git commit --author="Blayy23 <203657166+Blayy23@users.noreply.github.com>" -m "feat(classical): add HOG+HSV feature extraction and SVM baseline"
```

### 5.3. Quy tắc Commit theo Mốc (Checkpoint Commits)
- Chỉ commit sau khi đã **Verify** (chạy thực tế không lỗi và đạt Definition of Done của task).
- Kiểm tra `git status` trước khi `git add` để chắc chắn không commit nhầm `data/raw/`, `data/processed/`, hoặc trọng số nặng trong `models/`.
- Định dạng commit message theo chuẩn Conventional Commits ngắn gọn, rõ Task ID (khi áp dụng):
  - `docs(mgmt): initialize project workflow, plan, team split, progress and experiments`
  - `feat(data): implement 52-class EDA and leak-free ROI cropper [P1.2-P1.3]`
  - `feat(dip): add denoising, Lab-CLAHE preprocessing and safe augmentation [P2.1-P2.2]`
  - `exp(dl): train MobileNetV2 baseline and log metrics in EXPERIMENTS.md [P3.2]`
  - `feat(web): build upload demo and simulated dashcam mode [P5.1-P5.2]`

---

## 6. Quy trình Làm việc Bắt buộc Mỗi Phiên Chat

Mọi phiên làm việc của AI Agent phải tuân thủ đúng vòng đời **4 bước**:

```text
Plan  ──▶  Execute  ──▶  Verify  ──▶  Handoff
```

1. **Plan (Lập kế hoạch):**
   - Đọc 4 tệp khởi động (`AGENTS.md`, `docs/PROGRESS.md`, `docs/PLAN.md`, `docs/TEAM_SPLIT.md`).
   - Xác định rõ Task ID mục tiêu, Input/Output, người phụ trách và phạm vi thay đổi.
2. **Execute (Thực thi):**
   - Triển khai mã nguồn, thí nghiệm hoặc tài liệu theo đúng chuẩn kỹ thuật & luật chơi bài toán biển báo.
   - Không mở rộng phạm vi ngoài task được giao nếu chưa thống nhất với người dùng.
3. **Verify (Kiểm chứng thực tế):**
   - **Bắt buộc chạy kiểm chứng thực tế** (chạy script Python, kiểm tra output file/biểu đồ/metrics, kiểm tra Web Demo khởi chạy không lỗi, kiểm tra `git status`) trước khi đánh dấu `[x]` trong `docs/PLAN.md`.
   - Không bao giờ tick `[x]` nếu code chỉ mới viết ra mà chưa chạy kiểm tra ít nhất một lần hoặc chưa đạt đủ tiêu chí **Definition of Done**.
4. **Handoff (Bàn giao cuối phiên):**
   - Cập nhật tick `[x]` cho các task đã verify trong `docs/PLAN.md`.
   - Cập nhật kết quả chạy thực tế (nếu có huấn luyện/đánh giá) vào `docs/EXPERIMENTS.md`.
   - **Bắt buộc** cập nhật `docs/PROGRESS.md` gồm đủ 4 mục: Trạng thái hiện tại, Quyết định kỹ thuật đã chốt, Vấn đề/lưu ý hiện có, và Bước tiếp theo kèm prompt gợi ý cho phiên chat kế tiếp.
   - Commit checkpoint với đúng `user.name` / `user.email` (GitHub noreply) tương ứng thành viên phụ trách.
