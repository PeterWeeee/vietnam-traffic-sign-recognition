---
title: "Yêu cầu Đồ án Cuối kỳ - Môn Xử lý Ảnh Số (Adapted for Vietnam Traffic Sign Recognition)"
source_file: "C:\\ute\\Digital Image Processing\\YeuCau_DoAn_XuLyAnh.pdf"
source_pages: 3
course: "Xử lý Ảnh Số (Digital Image Processing)"
group: "Nhóm 08"
topic_vi: "Ứng dụng nhận dạng biển báo giao thông Việt Nam"
topic_en: "Vietnam Traffic Sign Recognition"
task_type: "Recognition (Classification)"
dataset_source: "https://www.kaggle.com/datasets/maitam/vietnamese-traffic-signs/data"
dataset_local_archive: "archive (WinRAR/ZIP)"
dataset_observed_stats:
  total_images: 3216
  image_format: ".jpg"
  sample_resolution: "960x540"
  num_classes: 52
  class_files: ["classes.txt", "classes_en.txt", "classes_vie.txt"]
  label_format: "YOLO txt (<class_id> <x_center> <y_center> <width> <height>)"
  predefined_splits:
    train_files: 2552
    test_files: 639
app_type: "Web demo upload ảnh biển báo"
app_extension: "Kết hợp camera xe máy/xe hơi giả lập (simulated dashcam/motorbike camera)"
report_min_pages: 40
citation_style: "IEEE"
evaluation_metrics_primary: ["Accuracy", "Precision", "Recall", "F1-score"]
evaluation_metrics_detection_optional: ["mAP", "IoU"]
---

# MỘT SỐ YÊU CẦU ĐỒ ÁN CUỐI KỲ — MÔN XỬ LÝ ẢNH SỐ

> Tài liệu này chuyển thể đầy đủ nội dung gốc từ [YeuCau_DoAn_XuLyAnh.pdf](file:///C:/ute/Digital%20Image%20Processing/YeuCau_DoAn_XuLyAnh.pdf) (3 trang), đồng thời cụ thể hóa các yêu cầu cho đề tài của **Nhóm 08**: **Ứng dụng nhận dạng biển báo giao thông Việt Nam**.

---

## Thông tin Đề tài Nhóm 08 (Quick Context for Agents)

| Hạng mục | Nội dung |
| :--- | :--- |
| **Tên đề tài** | Ứng dụng nhận dạng biển báo giao thông Việt Nam |
| **Mô tả bài toán** | Phân loại các biển báo đường bộ Việt Nam (dừng lại, cấm rẽ trái, giới hạn tốc độ, nguy hiểm, hiệu lệnh, chỉ dẫn...). |
| **Loại bài toán (Task)** | Recognition (Classification) — phân loại ảnh biển báo (có thể kèm bước trích xuất ROI từ ảnh đường phố/camera). |
| **Dataset** | Bộ dữ liệu **Vietnamese Traffic Signs** từ Kaggle (`https://www.kaggle.com/datasets/maitam/vietnamese-traffic-signs/data`), lưu cục bộ dưới dạng file nén `archive`. |
| **Ứng dụng Demo chính** | Web demo cho phép người dùng upload ảnh biển báo để tiền xử lý và phân loại. |
| **Hướng mở rộng Demo** | Kết hợp chế độ **camera xe máy/xe hơi giả lập** (simulated dashcam / motorbike camera stream) chạy pipeline nhận dạng trên khung hình liên tục. |

---

## YÊU CẦU BẮT BUỘC (5 Trụ cột Chấm điểm)

### 1. Có dataset hình ảnh thực tế

Sinh viên phải chuẩn bị một bộ dữ liệu hình ảnh phù hợp với đề tài, có thể dùng data gợi ý hoặc tự chọn lựa bổ sung.

#### Yêu cầu chung từ môn học
- **Nguồn dữ liệu**: Từ Kaggle, HuggingFace, GitHub hoặc tự thu thập (phải nêu rõ công cụ và quy trình thu thập hoặc bổ sung dữ liệu).
- **Mô tả dataset bắt buộc phải bao gồm**:
  - Kích thước ảnh (`width × height`)
  - Định dạng (`jpg`/`png`)
  - Số lớp và ý nghĩa của từng lớp
  - Tỉ lệ `train–validation–test`
  - Ví dụ hình ảnh minh họa
- **Tiền xử lý cơ bản**:
  - `Resize`
  - `Normalize`
  - `Augmentation` (`Flip`, `Rotate`…) nếu cần cho mô hình
- **Lưu ý quan trọng**: Dataset phải có minh chứng hình ảnh. **Không có dataset → đồ án không hợp lệ.**

#### Áp dụng cho đề tài Nhận dạng Biển báo Giao thông Việt Nam
- **Nguồn chính thức**: [Kaggle — Vietnamese Traffic Signs (`maitam/vietnamese-traffic-signs`)](https://www.kaggle.com/datasets/maitam/vietnamese-traffic-signs/data), tệp nén WinRAR `archive` (không commit dữ liệu thô lên Git).
- **Đặc tả dữ liệu thực tế ghi nhận từ `archive`**:
  - **Số lượng ảnh gốc**: `3.216` ảnh cảnh giao thông định dạng `.jpg` (kích thước mẫu kiểm tra: `960 × 540` px) kèm `3.216` tệp nhãn `.txt` chuẩn YOLO (`<class_id> <x_center> <y_center> <width> <height>`).
  - **Số lớp**: `52` lớp biển báo đường bộ Việt Nam, ánh xạ qua 3 tệp từ điển:
    - `classes.txt`: mã quy chuẩn biển báo (ví dụ: `W.224`, `W.205c`, `P.102`, `R.302a`, `P.123a`, `I.434a`, `R.303`…)
    - `classes_en.txt`: tên tiếng Anh (ví dụ: `Pedestrian Crossing`, `No Entry`, `No Left Turn`…)
    - `classes_vie.txt`: tên tiếng Việt đầy đủ (ví dụ: `Đường người đi bộ cắt ngang`, `Cấm đi ngược chiều`, `Cấm rẽ trái`…)
  - **Tách tập dữ liệu**: Thư mục `split_dataset/` có sẵn `train_files.txt` (`2.552` ảnh) và `test_files.txt` (`639` ảnh). Nhóm cần tách thêm tập **Validation** (ví dụ 10–20% từ `train_files.txt` theo stratified split theo lớp) để có đủ 3 tập `train–validation–test`.
  - **Chuẩn bị cho bài toán Classification (Recognition)**: Vì ảnh gốc là ảnh toàn cảnh đường phố chứa nhiều biển báo, cần bước **crop ROI (Region of Interest)** dựa trên bounding box trong `labels/*.txt` để tạo tập ảnh từng biển báo phục vụ huấn luyện và đánh giá mô hình Classification (đồng thời ghi rõ kích thước patch sau khi `Resize`, ví dụ `64×64`, `128×128`, hoặc `224×224`).
- **Lưu ý Augmentation cho biển báo giao thông**:
  - **Không áp dụng Horizontal Flip (lật ngang) bừa bãi** vì sẽ làm sai lệch ngữ nghĩa biển báo có hướng (ví dụ: `Cấm rẽ trái P.123a` ↔ `Cấm rẽ phải`, `Chỗ ngoặt nguy hiểm vòng bên trái W.201a` ↔ vòng bên phải).
  - Ưu tiên các phép tăng cường phù hợp thực tế camera xe máy/xe hơi: xoay góc nhỏ (`±10°–15°`), thay đổi độ sáng/tương phản (`Brightness/Contrast`), làm mờ chuyển động nhẹ (`Motion Blur`), thêm nhiễu (`Gaussian Noise`), thay đổi phối cảnh nhẹ (`Perspective`).

---

### 2. Có mô hình xử lý ảnh hoặc nhận dạng/nhận diện

Sinh viên phải xây dựng ít nhất **một pipeline hoàn chỉnh** cho bài toán.

#### Yêu cầu chung từ môn học
- **Triển khai ít nhất một thuật toán/mô hình chính**, ví dụ:
  - **Classical**: Canny Edge, Hough Transform, Otsu, Watershed, SIFT/SURF, Morphology…
  - **Deep Learning**: CNN, ResNet, MobileNet, YOLO, UNet…
- **Phải mô tả rõ**:
  - Vì sao chọn mô hình đó?
  - Input–output của mô hình
  - Sơ đồ pipeline xử lý ảnh
- **Nếu dùng Deep Learning, bắt buộc phải có**:
  - `Train/val/test split`
  - Biểu đồ `loss`, `accuracy`
  - Thông số huấn luyện: `Epoch`, `batch size`, `optimizer`, `learning rate`

#### Áp dụng cho đề tài Nhận dạng Biển báo Giao thông Việt Nam
- **Pipeline xử lý ảnh & nhận dạng đề xuất (kết hợp Xử lý ảnh cổ điển + Học sâu)**:
  1. **Tiền xử lý ảnh số (Digital Image Processing)**:
     - Giảm nhiễu (`Gaussian Blur` / `Median Filter`), chuẩn hóa ánh sáng trong điều kiện ngược sáng/mưa/bóng râm (`CLAHE` trên kênh L của không gian màu Lab hoặc kênh V của HSV).
     - (Nếu nhận dạng từ ảnh toàn cảnh / camera giả lập) Khoanh vùng ứng viên biển báo bằng lọc màu không gian `HSV`/`YCrCb` (đỏ, xanh dương, vàng) + phép toán hình thái học (`Morphology`: Opening/Closing) + tìm biên/đường bao (`Canny Edge` / `Contours`) hoặc mô hình phát hiện ROI nhẹ.
     - Chuẩn hóa ảnh biển báo đầu vào: `Resize` về kích thước cố định (`64×64` hoặc `224×224`), `Normalize` theo mean/std.
  2. **Mô hình phân loại (Recognition / Classification) — triển khai tối thiểu 2 hướng để so sánh**:
     - **Baseline xử lý ảnh cổ điển**: Trích xuất đặc trưng `HOG` (Histogram of Oriented Gradients) + đặc trưng màu (`Color Histogram` trong HSV) kết hợp bộ phân loại `SVM` / `Random Forest`.
     - **Mô hình Deep Learning chính**: `CNN` tự thiết kế và/hoặc Transfer Learning với `MobileNetV2`/`MobileNetV3` hoặc `ResNet18`/`ResNet50` (phù hợp tốc độ real-time cho web demo và camera giả lập).
  3. **Input – Output**:
     - **Input**: Ảnh biển báo RGB (upload trực tiếp) hoặc khung hình từ camera giả lập (qua bước tách ROI).
     - **Output**: Mã lớp biển báo (`classes.txt`), tên tiếng Việt (`classes_vie.txt`), tên tiếng Anh (`classes_en.txt`), độ tin cậy (`confidence score` / xác suất Top-K), và ảnh minh họa kết quả sau tiền xử lý.

---

### 3. Có báo cáo chuẩn khoa học

Nhóm sinh viên trình bày báo cáo theo định dạng khoa học, tuân thủ đúng cấu trúc bắt buộc, đồng thời đảm bảo tính chính xác về quy định canh lề và định dạng theo quy định của nhà trường.

#### Cấu trúc bắt buộc (8 phần)
1. **Giới thiệu đề tài** (Lý do chọn đề tài nhận dạng biển báo giao thông Việt Nam, mục tiêu, phạm vi, đóng góp của nhóm).
2. **Tổng quan lý thuyết xử lý ảnh** (Biểu diễn ảnh số, không gian màu RGB/HSV/Lab, lọc không gian & khử nhiễu, cân bằng histogram/CLAHE, phát hiện biên Canny, hình thái học, trích xuất đặc trưng HOG/CNN).
3. **Mô tả bài toán & dataset** (Đặc tả bài toán phân loại 52 lớp biển báo Việt Nam, nguồn Kaggle `maitam/vietnamese-traffic-signs`, cấu trúc `archive`, thống kê phân bố lớp, quy trình crop ROI, tách tập train/val/test, minh họa ảnh mẫu).
4. **Phương pháp đề xuất / mô hình** (Sơ đồ pipeline tổng thể, thiết kế tiền xử lý, kiến trúc mô hình Classical & Deep Learning, lý do chọn mô hình, siêu tham số huấn luyện).
5. **Thí nghiệm – kết quả – so sánh** (Môi trường thử nghiệm, biểu đồ loss/accuracy, bảng so sánh các kỹ thuật tiền xử lý & các mô hình theo Accuracy/Precision/Recall/F1-score, ma trận nhầm lẫn, phân tích lỗi).
6. **Demo ứng dụng** (Kiến trúc Web demo upload ảnh biển báo + mô-đun mở rộng camera xe máy/xe hơi giả lập, ảnh chụp giao diện và kết quả chạy thực tế).
7. **Kết luận & hướng phát triển** (Tổng kết kết quả đạt được, hạn chế, hướng cải thiện trên thiết bị nhúng/thời gian thực).
8. **Tài liệu tham khảo đúng chuẩn (IEEE)**

#### Tiêu chí bắt buộc khác
1. Báo cáo **tối thiểu 40 trang** (không tính phụ lục).
2. **Có hình minh họa quá trình xử lý** (ảnh gốc → ảnh khử nhiễu/tăng cường tương phản → ảnh trích ROI/đặc trưng → kết quả dự đoán).
3. **Có pseudo-code hoặc mô tả thuật toán** cho các bước tiền xử lý và pipeline nhận dạng.
4. **Không được copy** nội dung trên mạng hoặc từ tài liệu mà không có trích dẫn rõ ràng và đúng định dạng.

---

### 4. Có demo ứng dụng

Sinh viên phải triển khai dưới dạng một ứng dụng chạy được. Ứng dụng này sẽ trình diễn trực tiếp trong buổi báo cáo đồ án cuối môn học.

#### Yêu cầu chung từ môn học
- **Đầu vào**:
  - Chọn ảnh từ máy
  - Hoặc chụp ảnh bằng camera (nếu có)
- **Xử lý**: Chạy toàn bộ pipeline đã xây dựng.
- **Đầu ra**:
  - Hiển thị ảnh kết quả (nhãn, bounding box, segmentation mask…)
  - Kèm theo giá trị dự đoán (`accuracy`, `score`, `label`…)
- **Dạng ứng dụng được chấp nhận**:
  - Website (`Flask`, `Django`, `Streamlit`, `Gradio`): Framework đơn giản.
  - Ứng dụng desktop (`PyQt`, `Tkinter`): Ứng dụng đơn giản.

#### Áp dụng cho đề tài Nhóm 08
- **Chế độ cốt lõi (Web Demo Upload Ảnh)**:
  - Triển khai bằng **Streamlit** hoặc **FastAPI + Web UI** / **Gradio**.
  - Người dùng upload ảnh biển báo (`.jpg`/`.png`) từ máy tính hoặc chọn từ tập ảnh mẫu tích hợp sẵn.
  - Hệ thống chạy toàn bộ pipeline (tiền xử lý ảnh → phân loại mô hình) và hiển thị:
    - Ảnh gốc & ảnh sau các bước tiền xử lý (trực quan hóa pipeline Xử lý ảnh).
    - Tên biển báo tiếng Việt (`classes_vie.txt`), mã quy chuẩn (`classes.txt`), ý nghĩa/nhóm biển báo (Cấm, Nguy hiểm, Hiệu lệnh, Chỉ dẫn), xác suất dự đoán (`score`) và Top-3/Top-5 dự đoán.
- **Chế độ mở rộng (Camera xe máy / xe hơi giả lập)**:
  - Cho phép tải lên hoặc chọn video hành trình mẫu / chuỗi ảnh liên tiếp (hoặc bật webcam trực tiếp) mô phỏng góc nhìn camera gắn trên xe máy/ô tô.
  - Phát theo từng khung hình (FPS hiển thị trực tiếp), trích xuất/khoanh vùng biển báo (bounding box nếu có trên cảnh đường phố) và hiển thị nhãn + cảnh báo tức thời trên khung hình (ví dụ: *"Cảnh báo: Cấm rẽ trái (96.4%)"*).

---

### 5. Đánh giá kết quả — BẮT BUỘC

Sinh viên phải có phần đánh giá khoa học rõ ràng.

#### Yêu cầu chi tiết từ môn học
- **Chỉ số đánh giá (tùy bài toán)**:
  - **Classification (trọng tâm của đề tài)**: `Accuracy`, `Precision`, `Recall`, `F1-score` (tính cả Macro-avg và Weighted-avg do số lượng mẫu giữa 52 lớp biển báo có thể mất cân bằng).
  - **Detection (nếu kết hợp khoanh vùng ROI trên ảnh đường phố / camera giả lập)**: `mAP`, `IoU`.
  - **Segmentation (nếu thử nghiệm phân vùng theo màu sắc/Otsu)**: `Dice`, `IoU`.
- **Bảng so sánh kết quả**:
  - So sánh giữa **các mô hình** (ví dụ: `HOG + SVM` vs `Custom CNN` vs `MobileNetV2` vs `ResNet18`).
  - So sánh giữa **các kỹ thuật preprocessing** (ví dụ: Ảnh gốc resize vs Có CLAHE + khử nhiễu vs Có Data Augmentation).
- **Minh họa kết quả bằng hình ảnh**:
  - Ảnh gốc đầu vào.
  - Ảnh kết quả: Ảnh sau xử lý (ảnh tăng cường sáng/lọc nhiễu/mask màu/biên), ảnh dự đoán của mô hình (kèm nhãn và độ tin cậy).
- **Phân tích bắt buộc phải trả lời được**:
  - Vì sao mô hình tốt/xấu (phân tích đặc trưng hình học/màu sắc của các nhóm biển báo).
  - Lỗi thường gặp (nhầm lẫn giữa các biển tốc độ `50/60/80`, biển mờ/nhỏ ở xa, biển bị nghiêng/khuất cành cây, ngược sáng ban đêm/trời mưa).
  - Điều kiện hạn chế của dataset (mất cân bằng số lượng mẫu giữa các lớp hiếm và lớp phổ biến trong 52 lớp, kích thước ROI nhỏ trong ảnh `960×540`, điều kiện thời tiết).
  - Hướng cải thiện (cân bằng dữ liệu/Focal Loss/Weighted Sampling, tăng độ phân giải ROI, kết hợp detector chuyên dụng như YOLO + classifier nhẹ, tối ưu ONNX/TensorRT cho camera thời gian thực).

---

## Checklist Triển khai cho Nhóm & Các Agent

- [ ] **Dữ liệu (`data/`)**: Giải nén `archive` vào `data/raw/` (gitignored), viết script thống kê 52 lớp (`classes*.txt`), crop ROI chuẩn hóa cho bài toán Classification và tạo split `train / val / test` nhất quán.
- [ ] **Tiền xử lý & Thí nghiệm (`src/`, `notebooks/`)**: Cài đặt các phép tiền xử lý ảnh số (CLAHE, Denoising, HSV/Morphology, Canny, Resize/Normalize, Augmentation an toàn cho biển báo) và huấn luyện tối thiểu 1 mô hình Classical (`HOG + SVM`) + 1–2 mô hình Deep Learning (`MobileNetV2` / `ResNet18` / `CNN`).
- [ ] **Đánh giá khoa học (`notebooks/`, `models/`)**: Xuất biểu đồ `loss`/`accuracy`, Confusion Matrix, bảng so sánh giữa mô hình & kỹ thuật preprocessing (`Accuracy`, `Precision`, `Recall`, `F1-score`), lưu ảnh minh họa đúng/sai và phân tích lỗi.
- [ ] **Web Demo & Camera giả lập (`web/`)**: Xây dựng ứng dụng web upload ảnh biển báo chạy full pipeline, kèm tab/chế độ camera xe máy/xe hơi giả lập phát hiện & hiển thị kết quả trực quan.
- [ ] **Báo cáo khoa học (`docs/`)**: Hoàn thiện báo cáo tối thiểu 40 trang theo đúng 8 chương chuẩn, đầy đủ hình minh họa pipeline, pseudo-code, bảng so sánh và tài liệu tham khảo chuẩn IEEE.

--- Hết ---
