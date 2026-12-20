# BÁO CÁO ĐỒ ÁN CUỐI KỲ — MÔN XỬ LÝ ẢNH SỐ (DIGITAL IMAGE PROCESSING)

BỘ GIÁO DỤC VÀ ĐÀO TẠO
**TRƯỜNG ĐẠI HỌC CÔNG NGHỆ KỸ THUẬT TP. HỒ CHÍ MINH**
**KHOA CÔNG NGHỆ THÔNG TIN**

---

**ĐỀ TÀI:**
**ỨNG DỤNG NHẬN DẠNG BIỂN BÁO GIAO THÔNG TẠI VIỆT NAM**
*(Vietnam Traffic Sign Recognition Application)*

| Thông tin học phần & Nhóm thực hiện | Chi tiết |
| :--- | :--- |
| **Môn học** | Xử lý Ảnh Số (Digital Image Processing) |
| **Mã học phần** | *[Cập nhật mã học phần lớp DIP, ví dụ: DIPR...]* |
| **Giảng viên hướng dẫn** | ThS. Phù Khắc Anh *(anhpk@hcmute.edu.vn — xác nhận lại nếu khác)* |
| **Nhóm thực hiện** | Nhóm 08 |
| **Loại bài toán** | Nhận dạng / Phân loại biển báo giao thông (Recognition / Classification) |
| **Bộ dữ liệu** | Vietnamese Traffic Signs — Kaggle (`maitam/vietnamese-traffic-signs`) |
| **Ứng dụng Demo** | Web Demo upload ảnh biển báo & mở rộng Camera xe máy/xe hơi giả lập |
| **Kho mã nguồn (GitHub)** | `vietnam-traffic-sign-recognition` *(Cập nhật URL chính thức sau khi push)* |
| **Địa điểm & Thời gian** | TP. Hồ Chí Minh, tháng 12, năm 2026 |

**Danh sách sinh viên thực hiện (Nhóm 08):**
*(Ghi chú: Tên và MSSV dưới đây được đối chiếu từ tài liệu môn Xử lý Ảnh Số cùng thư mục; vui lòng kiểm tra và chỉnh sửa lại nếu danh sách Nhóm 08 chính thức có thay đổi, thay thế hoàn toàn phần mẫu Nhóm 04 – Lập trình Web trong bản gốc).*

| STT | Họ và Tên | MSSV | Vai trò dự kiến |
| :--- | :--- | :--- | :--- |
| 1 | Nguyễn Trí Thái | 24110330 | Dữ liệu 52 lớp, DIP Phân đoạn/Hình học (HSV+Morphology+Canny ROI Detector), `Custom CNN` |
| 2 | Nguyễn Tất Độ | 24110200 | Đặc trưng cổ điển (`HOG+HSV+SVM`), `ResNet18` & Ablation DIP, Đánh giá & Phân tích lỗi |
| 3 | Nguyễn Thành Thắng | 24110332 | DIP Nâng cao chất lượng (Denoise/CLAHE/Safe Aug), `MobileNetV2`, Web Demo & Camera giả lập |

---

## NHẬN XÉT VÀ ĐÁNH GIÁ CỦA GIẢNG VIÊN

- **Điểm hình thức & trình bày:** ....................................................................................
- **Điểm nội dung & thực nghiệm:** ..................................................................................
- **Điểm demo ứng dụng:** .............................................................................................
- **Nhận xét chung:** .....................................................................................................
- **Điểm tổng kết:** .................... / 10

---

## TÓM TẮT ĐỀ TÀI (ABSTRACT)

Trong bối cảnh mật độ phương tiện giao thông đường bộ tại Việt Nam ngày càng gia tăng, các hệ thống hỗ trợ lái xe nâng cao (ADAS) và cảnh báo thông minh đóng vai trò quan trọng nhằm giảm thiểu tai nạn giao thông. Đề tài **"Ứng dụng nhận dạng biển báo giao thông tại Việt Nam"** của **Nhóm 08** tập trung giải quyết bài toán **phân loại biển báo đường bộ Việt Nam** (biển cấm, biển nguy hiểm, biển hiệu lệnh, biển chỉ dẫn...) trên bộ dữ liệu thực tế **Vietnamese Traffic Signs** từ Kaggle gồm **3.216 ảnh cảnh giao thông** (`.jpg`), **8.334 vùng biển báo (ROI)** thuộc **52 lớp biển báo** theo quy chuẩn Việt Nam.

Hệ thống kết hợp các kỹ thuật **Xử lý ảnh số cổ điển** (lọc nhiễu Gaussian/Median, cân bằng sáng cục bộ CLAHE trong không gian màu Lab/HSV, phân đoạn màu HSV kết hợp phép toán hình thái học và phát hiện biên Canny khi cần khoanh vùng ứng viên) với **Học máy / Học sâu** (đối chiếu giữa phương pháp cổ điển **HOG + Color Histogram + SVM** và các mô hình mạng nơ-ron tích chập như **Custom CNN**, **MobileNetV2**, **ResNet18**). Sản phẩm cuối cùng được đóng gói thành một **Web Demo** cho phép người dùng tải lên ảnh biển báo để phân loại và trực quan hóa từng bước tiền xử lý, đồng thời mở rộng tích hợp chế độ **camera xe máy/xe hơi giả lập** xử lý chuỗi khung hình liên tục kèm cảnh báo trực quan.

---

## MỤC LỤC ĐỀ CƯƠNG BÁO CÁO (PHÂN BỔ MỤC TIÊU >= 40 TRANG)

Theo quy định chuẩn khoa học của môn **Xử lý Ảnh Số**, báo cáo chính thức có độ dài tối thiểu **40 trang** (không tính phụ lục) và tuân thủ đầy đủ **8 chương bắt buộc**:

| Phần / Chương | Nội dung trọng tâm | Mục tiêu số trang |
| :--- | :--- | :--- |
| Phần mở đầu | Trang bìa, Nhận xét GV, Tóm tắt, Mục lục, Danh mục Bảng/Hình/Thuật ngữ | ~4–5 trang (đánh số La Mã) |
| **Chương 1** | Giới thiệu đề tài | 3–4 trang |
| **Chương 2** | Tổng quan lý thuyết xử lý ảnh số | 8–10 trang |
| **Chương 3** | Mô tả bài toán & Bộ dữ liệu (Dataset) | 6–7 trang |
| **Chương 4** | Phương pháp đề xuất & Thiết kế mô hình | 8–10 trang |
| **Chương 5** | Thí nghiệm, Kết quả & So sánh khoa học | 8–10 trang |
| **Chương 6** | Thiết kế & Demo ứng dụng Web + Camera giả lập | 5–6 trang |
| **Chương 7** | Kết luận & Hướng phát triển | 2–3 trang |
| **Chương 8** | Tài liệu tham khảo (Chuẩn IEEE) | 1–2 trang |
| Phụ lục | Mã nguồn chính, Bảng 52 lớp đầy đủ, Link GitHub | Không tính vào 40 trang |

---

## DANH MỤC BẢNG BIỂU (DỰ KIẾN)

1. Bảng 1.1: Bảng phân công nhiệm vụ các thành viên Nhóm 08 và kế hoạch thực hiện.
2. Bảng 2.1: So sánh các không gian màu thường dùng trong nhận dạng biển báo (RGB, HSV, YCrCb, CIE Lab).
3. Bảng 2.2: So sánh các bộ lọc khử nhiễu không gian (Mean, Gaussian, Median, Bilateral).
4. Bảng 3.1: Thống kê tổng quan bộ dữ liệu Vietnamese Traffic Signs (`archive`).
5. Bảng 3.2: Phân nhóm 52 lớp biển báo Việt Nam theo Quy chuẩn QCVN 41:2019/BGTVT (Biển cấm P, Biển nguy hiểm W, Biển hiệu lệnh R, Biển chỉ dẫn I, Biển phụ S).
6. Bảng 3.3: Thống kê phân chia tập dữ liệu Train – Validation – Test (theo ảnh gốc và theo ROI đã crop).
7. Bảng 4.1: Cấu hình siêu tham số (Hyperparameters) huấn luyện các mô hình (HOG+SVM, Custom CNN, MobileNetV2, ResNet18).
8. Bảng 5.1: Bảng so sánh kết quả giữa các kỹ thuật tiền xử lý ảnh trên cùng một mô hình cơ sở.
9. Bảng 5.2: Bảng so sánh hiệu năng giữa các mô hình phân loại (Accuracy, Macro/Weighted Precision, Recall, F1-score, thời gian suy luận ms/ảnh).
10. Bảng 5.3: Tổng hợp các trường hợp lỗi điển hình và nguyên nhân suy giảm độ chính xác.
11. Bảng 6.1: Kịch bản kiểm thử chức năng Web Demo Upload ảnh và Camera giả lập.

---

## DANH MỤC HÌNH ẢNH (DỰ KIẾN)

1. Hình 1.1: Ví dụ một số biển báo giao thông Việt Nam trong điều kiện thực tế (nắng gắt, bóng râm, nghiêng góc, nhiều biển liền kề).
2. Hình 2.1: Minh họa chuyển đổi không gian màu RGB → HSV → Lab và tách ngưỡng màu đỏ/xanh/vàng.
3. Hình 2.2: Minh họa tác dụng của bộ lọc Median/Gaussian và tăng cường tương phản CLAHE.
4. Hình 2.3: Minh họa các bước của thuật toán phát hiện biên Canny và phép toán hình thái học Opening/Closing.
5. Hình 2.4: Trực quan hóa vector đặc trưng HOG trên ảnh biển báo giao thông.
6. Hình 3.1: Phân bố số lượng mẫu (bounding box) của 52 lớp trong bộ dữ liệu `archive` (thể hiện sự mất cân bằng dữ liệu).
7. Hình 3.2: Quy trình trích xuất vùng biển báo (Crop ROI) từ ảnh đường phố `960×540` và nhãn YOLO `.txt`.
8. Hình 3.3: Minh họa các phép Data Augmentation an toàn (Xoay nhẹ, Độ sáng/Tương phản, Motion Blur) và giải thích lý do tránh Horizontal Flip.
9. Hình 4.1: Sơ đồ kiến trúc Pipeline tổng thể của hệ thống (từ ảnh đầu vào → Tiền xử lý → Trích xuất ROI/Đặc trưng → Phân loại → Đầu ra).
10. Hình 4.2: Kiến trúc chi tiết mô hình Custom CNN và luồng Transfer Learning với MobileNetV2 / ResNet18.
11. Hình 5.1: Biểu đồ đường cong `Training/Validation Loss` và `Accuracy` theo từng Epoch.
12. Hình 5.2: Ma trận nhầm lẫn (Confusion Matrix) trên tập Test (52 lớp hoặc nhóm lớp dễ nhầm lẫn).
13. Hình 5.3: Minh họa trực quan hóa trước và sau xử lý (Ảnh gốc → Khử nhiễu/CLAHE → Dự đoán đúng & sai).
14. Hình 6.1: Giao diện Web Demo chế độ Upload ảnh biển báo và hiển thị các bước xử lý ảnh trung gian.
15. Hình 6.2: Giao diện chế độ mở rộng Camera xe máy/xe hơi giả lập nhận dạng theo khung hình và cảnh báo tốc độ/biển cấm.

---

## DANH MỤC THUẬT NGỮ VÀ TỪ VIẾT TẮT

| Thuật ngữ / Viết tắt | Ý nghĩa tiếng Anh | Giải thích tiếng Việt |
| :--- | :--- | :--- |
| **DIP** | Digital Image Processing | Xử lý ảnh số |
| **ADAS** | Advanced Driver Assistance Systems | Hệ thống hỗ trợ lái xe nâng cao |
| **ROI** | Region of Interest | Vùng quan tâm (vùng chứa biển báo cần nhận dạng) |
| **RGB / HSV / Lab** | Red-Green-Blue / Hue-Saturation-Value / Lightness-a-b | Các không gian biểu diễn màu sắc ảnh số |
| **CLAHE** | Contrast Limited Adaptive Histogram Equalization | Cân bằng lược đồ xám thích nghi có giới hạn độ tương phản |
| **HOG** | Histogram of Oriented Gradients | Lược đồ hướng gradient (đặc trưng hình dạng cổ điển) |
| **SVM** | Support Vector Machine | Máy vector hỗ trợ (thuật toán phân loại học máy) |
| **CNN** | Convolutional Neural Network | Mạng nơ-ron tích chập |
| **FPS** | Frames Per Second | Số khung hình xử lý trên giây |
| **IoU / mAP** | Intersection over Union / Mean Average Precision | Độ chồng lấn vùng và Độ chính xác trung bình (khi đánh giá phát hiện vùng) |

---

# CHƯƠNG 1: GIỚI THIỆU ĐỀ TÀI

## 1.1. Lý do chọn đề tài và bối cảnh thực tiễn

- Giao thông tại Việt Nam có đặc thù mật độ xe máy và ô tô rất cao, hệ thống biển báo đa dạng (biển cấm, biển nguy hiểm, biển hiệu lệnh, biển chỉ dẫn, biển phụ tiếng Việt) thường bị che khuất một phần bởi cây xanh, dây điện, hoặc chịu tác động của thời tiết (nắng gắt, mưa, ngược sáng).
- Khác với các bộ dữ liệu châu Âu (như GTSRB của Đức), biển báo Việt Nam theo quy chuẩn **QCVN 41:2019/BGTVT** có nhiều biến thể ký tự tiếng Việt và biển phụ đi kèm (`P.106a*Xe tải`, `P.127*40/50/60/80`, `S.505a*Xe máy`...).
- Bài toán nhận dạng biển báo giao thông là cầu nối tiêu biểu giữa **Xử lý ảnh số cổ điển** (lọc nhiễu, hiệu chỉnh tương phản, phân tích không gian màu, hình thái học, trích chọn đặc trưng cạnh/gradient) và **Thị giác máy tính hiện đại** (mạng CNN/Transfer Learning).

## 1.2. Mục tiêu đề tài

1. Xây dựng quy trình tiền xử lý ảnh số hiệu quả để nâng cao chất lượng ảnh biển báo trong các điều kiện ánh sáng và độ phân giải khác nhau.
2. Nghiên cứu, cài đặt và so sánh ít nhất **2 hướng tiếp cận mô hình**: phương pháp cổ điển (**HOG + Color Histogram + SVM**) và phương pháp học sâu (**Custom CNN**, **MobileNetV2** / **ResNet18**) cho bài toán phân loại 52 lớp biển báo Việt Nam.
3. Đánh giá định lượng và định tính đầy đủ theo chuẩn khoa học (`Accuracy`, `Precision`, `Recall`, `F1-score`, `Confusion Matrix`, so sánh kỹ thuật tiền xử lý, phân tích lỗi).
4. Triển khai **Web Demo** cho phép người dùng upload ảnh biển báo để kiểm thử trực tiếp toàn bộ pipeline và mở rộng tính năng **camera xe máy/xe hơi giả lập** chạy nhận dạng theo khung hình video/chuỗi ảnh.

## 1.3. Phạm vi và đối tượng nghiên cứu

- **Đối tượng:** 52 lớp biển báo giao thông đường bộ Việt Nam trong bộ dữ liệu **Vietnamese Traffic Signs** (Kaggle).
- **Trọng tâm bài toán:** **Recognition (Classification)** — phân loại chính xác nhãn biển báo từ ảnh biển báo (ROI) người dùng tải lên; đồng thời bổ sung bước **khoanh vùng ứng viên biển báo (ROI Detection/Localization)** ở mức tiền xử lý màu sắc/hình dạng hoặc mô-đun hỗ trợ khi chạy trên ảnh toàn cảnh từ camera giả lập.
- **Giới hạn:** Tập trung vào điều kiện ảnh ban ngày và chập tối trong dữ liệu thu thập; chưa triển khai trực tiếp lên phần cứng nhúng chuyên dụng (Jetson/MCU) mà mô phỏng thời gian thực trên máy tính qua Web Demo.

## 1.4. Đóng góp chính của nhóm

- Chuẩn hóa lại bộ dữ liệu Kaggle (chuyển đổi từ nhãn YOLO sang tập ROI phân loại 52 lớp có kiểm soát rò rỉ dữ liệu theo ảnh gốc và xử lý mất cân bằng lớp).
- Đề xuất chuỗi tiền xử lý kết hợp **Median/Gaussian Denoising + CLAHE (Lab) + Gamma Correction** giúp cải thiện rõ rệt khả năng nhận dạng ở các ảnh ngược sáng/mờ.
- Xây dựng ứng dụng Web trực quan hiển thị **cả ảnh trung gian qua từng bước xử lý ảnh** lẫn **chế độ giả lập góc nhìn camera hành trình xe máy/ô tô**.

---

# CHƯƠNG 2: TỔNG QUAN LÝ THUYẾT XỬ LÝ ẢNH SỐ

*(Chương này trình bày nền tảng toán học và thuật toán xử lý ảnh phục vụ trực tiếp cho pipeline của đề tài, không liệt kê lan man các kiến thức không sử dụng).*

## 2.1. Biểu diễn ảnh số và các không gian màu

- Biểu diễn ma trận ảnh mức xám `f(x, y)` kích thước `M × N` và ảnh màu đa kênh.
- **Không gian màu RGB:** Dễ thu nhận từ cảm biến camera nhưng nhạy cảm mạnh với sự thay đổi cường độ chiếu sáng.
- **Không gian màu HSV (Hue – Saturation – Value):** Tách rời thông tin sắc độ (`H`) khỏi độ bão hòa (`S`) và độ sáng (`V`), rất phù hợp để lọc vùng màu đặc trưng của biển báo Việt Nam (màu đỏ ở biển cấm/nguy hiểm, màu xanh dương ở biển hiệu lệnh/chỉ dẫn, màu vàng ở nền biển nguy hiểm).
- **Không gian màu CIE Lab:** Tách kênh độ chói `L*` độc lập với hai kênh màu `a*`, `b*`, cho phép cân bằng sáng mà không làm biến dạng tông màu gốc của biển báo.

## 2.2. Tiền xử lý và tăng cường chất lượng ảnh (Image Enhancement)

- **Biến đổi cường độ sáng & Gamma Correction:** Hiệu chỉnh độ sáng phi tuyến cho ảnh thiếu sáng hoặc chói nắng (`s = c · r^γ`).
- **Khử nhiễu trong miền không gian:**
  - Bộ lọc tuyến tính **Gaussian Filter** (làm mịn nhiễu Gauss, giữ biên tốt hơn lọc trung bình).
  - Bộ lọc phi tuyến **Median Filter** (khử hiệu quả nhiễu muối tiêu mà ít làm mờ cạnh sắc nét của chữ số tốc độ trên biển báo).
- **Cân bằng lược đồ xám và CLAHE:** So sánh Histogram Equalization toàn cục (dễ gây khuếch đại nhiễu vùng nền) với **CLAHE (Contrast Limited Adaptive Histogram Equalization)** chia lưới ô cục bộ và cắt ngưỡng phân phối để tăng tương phản chi tiết chữ/biểu tượng trên biển báo.

## 2.3. Phân đoạn, phép toán hình thái học và phát hiện biên

- **Phân đoạn theo ngưỡng màu & Otsu Thresholding:** Tạo mặt nạ nhị phân ứng viên biển báo từ ngưỡng HSV.
- **Phép toán hình thái học (Morphological Operations):** Phép co (`Erosion`), giãn (`Dilation`), mở (`Opening` — loại bỏ nhiễu đốm nhỏ) và đóng (`Closing` — lấp đầy lỗ hổng bên trong biển báo).
- **Phát hiện biên Canny (Canny Edge Detection):** Các bước làm mịn Gauss, tính gradient (Sobel), triệt tiêu cực đại cục bộ (Non-Maximum Suppression) và ngưỡng trễ hai mức (Hysteresis Thresholding) để trích xuất đường bao hình tròn, hình tam giác, hình chữ nhật của biển báo.

## 2.4. Lý thuyết trích xuất đặc trưng và mô hình phân loại

- **Đặc trưng cổ điển HOG (Histogram of Oriented Gradients):** Tính độ lớn và hướng gradient theo từng cell/block, chuẩn hóa L2-Hys để mô tả hình dạng viền và ký tự bên trong biển báo (rất hiệu quả với hình dạng chuẩn của biển giao thông).
- **Thuật toán SVM (Support Vector Machine):** Siêu phẳng phân tách tối ưu và hàm nhân (RBF / Linear) cho bài toán phân loại đa lớp.
- **Mạng nơ-ron tích chập (CNN) và Transfer Learning:**
  - Cơ chế tích chập 2D, hàm kích hoạt ReLU, Batch Normalization, Pooling, Global Average Pooling.
  - Kiến trúc nhẹ **MobileNetV2** (Depthwise Separable Convolution & Inverted Residuals — tối ưu tốc độ cho camera giả lập) và **ResNet18** (Residual Skip Connections — trích xuất đặc trưng sâu ổn định).

---

# CHƯƠNG 3: MÔ TẢ BÀI TOÁN VÀ BỘ DỮ LIỆU

## 3.1. Phát biểu bài toán

- **Đầu vào (Input):** Ảnh RGB chứa biển báo giao thông (kích thước bất kỳ từ người dùng upload) hoặc khung hình liên tiếp (`960×540` / `1280×720`) từ chế độ camera xe máy/xe hơi giả lập.
- **Nhiệm vụ (Task):** Tiền xử lý ảnh, chuẩn hóa vùng biển báo (ROI) và phân loại vào đúng **1 trong 52 lớp biển báo giao thông Việt Nam**.
- **Đầu ra (Output):** Mã quy chuẩn (`classes.txt`, ví dụ `P.123a`), tên tiếng Việt (`classes_vie.txt`, ví dụ `Cấm rẽ trái`), tên tiếng Anh (`classes_en.txt`), nhóm biển báo, độ tin cậy (`Confidence Score %`), Top-K dự đoán và chuỗi ảnh trực quan hóa quá trình tiền xử lý.

## 3.2. Đặc tả bộ dữ liệu Vietnamese Traffic Signs

- **Nguồn dữ liệu:** Bộ dữ liệu công khai trên Kaggle tại `https://www.kaggle.com/datasets/maitam/vietnamese-traffic-signs/data` (lưu trữ cục bộ dưới dạng file nén `archive`).
- **Thống kê cấu trúc thực tế ghi nhận từ `archive`:**
  - **Tổng số ảnh gốc:** `3.216` ảnh cảnh đường phố Việt Nam định dạng `.jpg` (kích thước mẫu phổ biến: `960 × 540` px).
  - **Tệp nhãn:** `3.216` tệp `.txt` định dạng YOLO (`<class_id> <x_center> <y_center> <width> <height>` chuẩn hóa trong `[0, 1]`), trong đó có `25` tệp nhãn rỗng (ảnh nền không chứa biển báo) và `3.191` ảnh có nhãn.
  - **Tổng số thực thể biển báo (ROI bounding boxes):** `8.334` biển báo được gán nhãn thuộc đầy đủ **52 lớp**.
  - **Từ điển ánh xạ lớp:** `classes.txt` (mã quy chuẩn), `classes_vie.txt` (tên tiếng Việt), `classes_en.txt` (tên tiếng Anh).
  - **Tập chia có sẵn (`split_dataset/`):** `train_files.txt` (`2.552` ảnh) và `test_files.txt` (`639` ảnh).

| Nhóm biển báo theo QCVN | Tiền tố mã | Số lượng lớp tiêu biểu | Ví dụ trong `classes.txt` / `classes_vie.txt` |
| :--- | :--- | :--- | :--- |
| Biển báo cấm | `P.*`, `B.*` | 19 lớp | `P.102` (Cấm đi ngược chiều), `P.123a` (Cấm rẽ trái), `P.130` (Cấm dừng và đỗ xe), `P.127*50/60/80/40` (Giới hạn tốc độ) |
| Biển báo nguy hiểm | `W.*` | 19 lớp | `W.224` (Đường người đi bộ cắt ngang), `W.205c` (Ngã ba bên phải), `W.245a` (Đi chậm), `W.210` (Giao đường sắt) |
| Biển hiệu lệnh | `R.*` | 4 lớp | `R.302a` (Phải đi vòng sang bên phải), `R.303` (Vòng xuyến), `R.301e` (Chỉ được rẽ trái), `R.415a` (Gộp làn đường) |
| Biển chỉ dẫn | `I.*` | 3 lớp | `I.434a` (Bến xe buýt), `I.409` (Chỗ quay xe), `I.407a` (Đường một chiều) |
| Biển phụ & Khác | `S.*`, `Camera` | 7 lớp (kèm nhóm phụ) | `S.505a*Xe máy`, `S.505a*Xe tải`, `Camera` (Đường có camera giám sát) |

## 3.3. Thách thức của bộ dữ liệu và quy trình chuẩn bị dữ liệu

1. **Mất cân bằng lớp nghiêm trọng (Class Imbalance):** Qua thống kê trực tiếp trên `archive/labels`, lớp phổ biến nhất là `P.130` (Cấm dừng và đỗ xe) có **1.071 mẫu**, trong khi các lớp hiếm như `W.246c` chỉ có **5 mẫu** và `W.233` chỉ có **3 mẫu**. Cần áp dụng chiến lược **Class Weighting / WeightedRandomSampler** và **Data Augmentation có chọn lọc** cho các lớp thiểu số.
2. **Chống rò rỉ dữ liệu (Data Leakage Prevention):** Một ảnh đường phố `960×540` có thể chứa nhiều biển báo gần nhau. Toàn bộ ROI crop từ một ảnh trong `train_files.txt` chỉ được phép nằm trong tập Train hoặc Validation (tách theo `image_id` ở mức ảnh gốc trước khi crop), tuyệt đối giữ nguyên các ROI từ `test_files.txt` cho tập Test độc lập.
3. **Quy trình trích xuất ROI & Chia tập Train – Validation – Test:**
   - Từ `train_files.txt` (`2.552` ảnh): tách theo tỷ lệ `85% Train` (~`2.169` ảnh) / `15% Validation` (~`383` ảnh) có phân tầng theo lớp.
   - Từ `test_files.txt` (`639` ảnh): giữ nguyên làm tập **Test độc lập**.
   - Crop từng bounding box kèm lề biên an toàn (`padding 5–10%`), loại bỏ các box quá mờ/quá nhỏ nếu kích thước `< 12×12 px` (ghi nhận rõ số lượng lọc bỏ).
4. **Quy tắc Data Augmentation đặc thù cho biển báo giao thông:**
   - **KHÔNG sử dụng Horizontal Flip (lật ngang)** vì sẽ đảo ngược ý nghĩa các biển báo có hướng như `P.123a` (Cấm rẽ trái) ↔ `P.123b` (Cấm rẽ phải), `W.201a` ↔ `W.201b`, `R.302a`.
   - **Chỉ sử dụng các phép biến đổi bảo toàn ngữ nghĩa:** Xoay góc nhỏ (`±10°`), dịch chuyển/thu phóng nhẹ (`±8%`), biến đổi độ sáng/tương phản (`Brightness/Contrast`), làm mờ chuyển động nhẹ (`Motion Blur` giả lập xe chạy), nhiễu Gauss nhẹ.

---

# CHƯƠNG 4: PHƯƠNG PHÁP ĐỀ XUẤT VÀ MÔ HÌNH

## 4.1. Kiến trúc Pipeline tổng thể

Hệ thống xử lý theo quy trình khép kín gồm 4 giai đoạn chính:

1. **Giai đoạn 1 — Thu nhận ảnh đầu vào:** Ảnh biển báo upload trực tiếp từ người dùng hoặc khung hình trích xuất từ luồng video camera xe máy/xe hơi giả lập.
2. **Giai đoạn 2 — Tiền xử lý & Tăng cường ảnh số (DIP):**
   - Khử nhiễu bằng **Gaussian Blur** (kernel `3×3`) hoặc **Median Filter** (kernel `3×3`).
   - Chuẩn hóa ánh sáng bằng **CLAHE** trên kênh `L` của không gian màu `CIE Lab` (`clipLimit = 2.0`, `tileGridSize = (4, 4)`), sau đó chuyển ngược về `RGB`.
   - *(Tùy chọn cho chế độ Camera giả lập / ảnh toàn cảnh)*: Phát hiện ứng viên ROI biển báo bằng lọc màu `HSV` (đỏ, xanh dương, vàng) + phép toán hình thái học `Opening`/`Closing` + tìm biên `Canny` & lọc tỷ lệ khung hình vuông/tròn/tam giác (`Contours`), hoặc dùng bộ detector nhẹ để cắt vùng biển báo trước khi đưa vào bộ phân loại.
   - `Resize` vùng biển báo về kích thước chuẩn (`64×64` cho HOG+SVM/Custom CNN và `224×224` cho MobileNetV2/ResNet18) và `Normalize` giá trị pixel.
3. **Giai đoạn 3 — Trích xuất đặc trưng & Phân loại (Recognition):**
   - **Nhánh 1 (Classical DIP + ML):** Trích xuất vector **HOG** + **HSV Color Histogram** → chuẩn hóa StandardScaler → phân loại bằng **SVM (RBF Kernel)**.
   - **Nhánh 2 (Deep Learning):** Huấn luyện và đối chiếu **Custom CNN** (nhẹ, huấn luyện từ đầu) và **MobileNetV2 / ResNet18** (Transfer Learning từ ImageNet, thay lớp phân loại đầu ra `52` lớp, sử dụng `CrossEntropyLoss` có trọng số lớp hoặc `Label Smoothing`).
4. **Giai đoạn 4 — Hậu xử lý & Hiển thị kết quả:** Ánh xạ `class_id` sang mã quy chuẩn + tên tiếng Việt + nhóm cảnh báo, tính xác suất Softmax Top-3, và làm mượt kết quả theo chuỗi khung hình (`Temporal Smoothing / Majority Voting` trên cửa sổ `N` khung hình) đối với chế độ camera giả lập.

## 4.2. Mã giả (Pseudo-code) cho Pipeline Tiền xử lý & Nhận dạng

```text
Algorithm 1: Traffic Sign Preprocessing and Recognition Pipeline
Input:  Image I_raw (RGB), Mode (SINGLE_SIGN | DASHCAM_FRAME), Model M
Output: List of (BoundingBox, ClassID, SignNameVI, Confidence), ProcessedPreview

1.  I_denoise <- MedianOrGaussianFilter(I_raw, ksize=3)
2.  I_lab     <- ConvertColor(I_denoise, RGB -> CIE_Lab)
3.  L, a, b   <- SplitChannels(I_lab)
4.  L_eq      <- ApplyCLAHE(L, clipLimit=2.0, grid=(4, 4))
5.  I_enh     <- ConvertColor(MergeChannels(L_eq, a, b), CIE_Lab -> RGB)
6.
7.  If Mode == SINGLE_SIGN:
8.      ROIs <- [ (FullBox(I_enh), I_enh) ]
9.  Else:  // DASHCAM_FRAME (Chế độ camera xe máy/xe hơi giả lập)
10.     I_hsv   <- ConvertColor(I_enh, RGB -> HSV)
11.     Mask    <- ColorMaskRed(I_hsv) OR ColorMaskBlue(I_hsv) OR ColorMaskYellow(I_hsv)
12.     Mask    <- MorphClose(MorphOpen(Mask, kernel=3x3), kernel=5x5)
13.     Edges   <- CannyEdge(Grayscale(I_enh), low=50, high=150)
14.     ROIs    <- ExtractCandidateBoxes(Mask, Edges, min_area, aspect_ratio)
15.
16. Results <- []
17. For each (Box, CropImg) in ROIs:
18.     Img_resized <- Resize(CropImg, target_size)      // 64x64 hoặc 224x224
19.     Img_norm    <- Normalize(Img_resized, mean, std)
20.     Probs       <- Softmax(M.Predict(Img_norm))
21.     ClassID     <- ArgMax(Probs)
22.     Conf        <- Probs[ClassID]
23.     If Conf >= CONF_THRESHOLD:
24.         Results.append((Box, ClassID, MapVietnameseName(ClassID), Conf))
25. Return Results, I_enh
```

## 4.3. Lý do lựa chọn mô hình và thiết lập siêu tham số

- **HOG + SVM:** Đại diện tiêu biểu cho hướng xử lý ảnh cổ điển, giúp kiểm chứng hiệu quả của đặc trưng hình học biên cạnh + phân bố màu mà không cần GPU mạnh; làm baseline đối chứng trực tiếp với Deep Learning.
- **Custom CNN (4–5 khối Conv-BN-ReLU-Pool):** Giúp chứng minh khả năng tự thiết kế kiến trúc mạng phù hợp ảnh kích thước nhỏ `64×64`, ít tham số, dễ phân tích bản đồ đặc trưng (`Feature Maps`).
- **MobileNetV2 (Transfer Learning):** Tận dụng bộ lọc đặc trưng đã học từ ImageNet, kích thước mô hình gọn (~9–14 MB), tốc độ suy luận nhanh phù hợp triển khai Web Demo và chạy luồng camera giả lập trên CPU.
- **ResNet18 (Transfer Learning):** Đối trọng có độ sâu và kết nối dư giúp giữ thông tin chi tiết ở các biển báo phức tạp (ví dụ phân biệt tốc độ `40 / 50 / 60 / 80`).

| Mô hình | Kích thước đầu vào | Optimizer / Thuật toán | Learning Rate | Batch Size | Epochs | Loss / Regularization |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| HOG + Color Hist + SVM | `64 × 64` | RBF Kernel (`C`, `gamma` GridSearch) | Không áp dụng | Toàn tập Train | Không áp dụng | L2 Regularization (`C`) |
| Custom CNN | `64 × 64` | AdamW | `1e-3` (CosineAnnealingLR) | `64` | `40–50` | Weighted CrossEntropy + Dropout `0.3` |
| MobileNetV2 | `224 × 224` | AdamW | `3e-4` (Warmup + Cosine) | `32` | `25–35` | Weighted CrossEntropy + Label Smoothing `0.1` |
| ResNet18 | `224 × 224` | AdamW | `3e-4` (CosineAnnealingLR) | `32` | `25–35` | Weighted CrossEntropy + Weight Decay `1e-4` |

---

# CHƯƠNG 5: THÍ NGHIỆM, KẾT QUẢ VÀ SO SÁNH

*(Lưu ý: Các bảng dưới đây là khung thí nghiệm chuẩn khoa học sẽ được điền đầy đủ số liệu thực nghiệm và biểu đồ thật sau khi chạy huấn luyện trong `notebooks/` và `src/`).*

## 5.1. Môi trường thực nghiệm và chỉ số đánh giá

- **Môi trường phần cứng & phần mềm:** Python 3.x, PyTorch / Torchvision, OpenCV, Scikit-image, Scikit-learn, thông số CPU/GPU cụ thể.
- **Chỉ số đánh giá bắt buộc cho bài toán Classification:**
  - `Accuracy` (độ chính xác tổng thể).
  - `Macro Precision`, `Macro Recall`, `Macro F1-score` (đặc biệt quan trọng để phản ánh công bằng hiệu năng trên các lớp ít mẫu trong 52 lớp).
  - `Weighted Precision`, `Weighted Recall`, `Weighted F1-score`.
  - **Thời gian suy luận trung bình (`ms/ảnh`)** để đánh giá tính khả thi cho chế độ camera giả lập.
  - *(Bổ sung nếu đánh giá bước khoanh vùng ROI trên toàn khung hình)*: `IoU`, `mAP@0.5`.

## 5.2. So sánh ảnh hưởng của các kỹ thuật tiền xử lý ảnh

*Kế hoạch thí nghiệm cố định một mô hình (ví dụ MobileNetV2 hoặc Custom CNN) và thay đổi lần lượt cấu hình tiền xử lý trên tập Validation/Test:*

| Cấu hình tiền xử lý | Accuracy (%) | Macro F1-score (%) | Weighted F1-score (%) | Nhận xét trực quan |
| :--- | :--- | :--- | :--- | :--- |
| Mức 0: Chỉ Resize + Normalize (Baseline thô) | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | Nhạy với ảnh tối/chói sáng |
| Mức 1: Baseline + Khử nhiễu (Gaussian / Median) | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | Giảm nhiễu hạt ở ROI kích thước nhỏ |
| Mức 2: Baseline + CLAHE (trên kênh L - Lab) | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | Nổi bật chữ số tốc độ và viền biển |
| Mức 3: Kết hợp đầy đủ (Denoise + CLAHE + Safe Augmentation) | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | Kỳ vọng ổn định nhất trên các lớp hiếm |

## 5.3. So sánh hiệu năng giữa các mô hình

| Mô hình | Accuracy (%) | Macro Precision (%) | Macro Recall (%) | Macro F1 (%) | Weighted F1 (%) | Latency (ms/ảnh) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Classical: HOG + HSV Hist + SVM | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* |
| Deep Learning 1: Custom CNN | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* |
| Deep Learning 2: MobileNetV2 (Pretrained) | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* |
| Deep Learning 3: ResNet18 (Pretrained) | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* | *[Kết quả TN]* |

## 5.4. Biểu đồ huấn luyện, minh họa kết quả và phân tích lỗi

- **Biểu đồ Training / Validation Loss & Accuracy:** Kiểm tra hiện tượng overfitting ở các lớp ít mẫu và điểm hội tụ theo epoch.
- **Minh họa trực quan bằng hình ảnh:** Trình bày bộ 3 ảnh song song (`Ảnh gốc` → `Ảnh sau tiền xử lý CLAHE/Denoise` → `Kết quả dự đoán kèm nhãn & độ tin cậy`), bao gồm cả trường hợp đúng và trường hợp sai.
- **Phân tích nguyên nhân và lỗi thường gặp:**
  1. Nhầm lẫn giữa các biển báo cùng hình tròn đỏ và chỉ khác chữ số bên trong (`P.127*40`, `P.127*50`, `P.127*60`, `P.127*80`) khi ROI gốc có độ phân giải thấp hoặc bị nhòe chuyển động.
  2. Suy giảm độ chính xác trên các lớp cực hiếm (`W.233` có 3 mẫu, `W.246c` có 5 mẫu, `W.203b` có 11 mẫu).
  3. Nhiễu cảnh nền, cành cây che khuất một góc biển báo, hoặc ánh sáng ngược chiều làm sai lệch sắc độ màu đỏ/xanh.
- **Đánh giá hạn chế của dataset & hướng khắc phục:** Phân tích giới hạn độ phân giải ROI từ ảnh `960×540`, mất cân bằng 52 lớp, và đề xuất giải pháp (Focal Loss, bổ sung dữ liệu tổng hợp/tăng cường có kiểm soát, Super-Resolution nhẹ cho ROI nhỏ).

---

# CHƯƠNG 6: THIẾT KẾ VÀ DEMO ỨNG DỤNG

## 6.1. Kiến trúc hệ thống Demo

- **Công nghệ đề xuất:** **Streamlit** (hoặc **FastAPI + HTML/JS**) chạy cục bộ trên trình duyệt, kết nối trực tiếp với module tiền xử lý (`src/preprocessing.py`) và bộ suy luận mô hình đã huấn luyện (`models/`).
- **Cấu trúc giao diện gồm 2 chế độ hoạt động:**

### Chế độ 1: Web Demo Upload Ảnh Biển Báo (Chế độ cốt lõi)
- Cho phép người dùng tải lên ảnh (`.jpg`, `.png`) hoặc chọn nhanh từ thư viện ảnh mẫu kiểm thử.
- Tùy chọn bật/tắt các bộ lọc tiền xử lý (Khử nhiễu Gaussian/Median, CLAHE, Lọc màu HSV, Canny Edge) để quan sát trực tiếp sự thay đổi ảnh đầu vào.
- Hiển thị kết quả phân loại:
  - Ảnh gốc và ảnh sau tiền xử lý đặt cạnh nhau.
  - Mã biển báo (`classes.txt`), tên tiếng Việt (`classes_vie.txt`), tên tiếng Anh (`classes_en.txt`), nhóm biển báo và ý nghĩa giao thông.
  - Độ tin cậy (`Confidence %`) kèm biểu đồ thanh ngang **Top-3 / Top-5 dự đoán**.

### Chế độ 2: Camera Xe Máy / Xe Hơi Giả Lập (Chế độ mở rộng)
- Cho phép tải lên một đoạn video hành trình ngắn (`.mp4`) hoặc chạy chuỗi khung hình đường phố tuần tự mô phỏng góc nhìn camera gắn trên đầu xe máy / kính lái ô tô.
- Hệ thống xử lý từng khung hình (hiển thị **FPS** và độ trễ xử lý theo thời gian thực):
  - Bước khoanh vùng ứng viên biển báo (HSV + Morphology + Contours hoặc detector ROI) vẽ **bounding box** trực tiếp lên khung hình.
  - Đưa ROI qua bộ phân loại để gắn nhãn tiếng Việt và thanh cảnh báo trực quan ở góc màn hình (ví dụ: *"Cảnh báo phía trước: Cấm rẽ trái (95.8%)"* hoặc *"Giới hạn tốc độ 50 km/h"*).
  - Hỗ trợ làm mượt kết quả qua nhiều khung hình liên tiếp để tránh nhảy nhãn giả (flickering) khi xe rung lắc.

---

# CHƯƠNG 7: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 7.1. Kết luận

- Tổng kết toàn bộ kết quả xây dựng pipeline nhận dạng biển báo giao thông Việt Nam từ khâu chuẩn bị dữ liệu 52 lớp, tiền xử lý ảnh số, so sánh mô hình cổ điển với học sâu, đến hoàn thiện Web Demo và chế độ camera giả lập.
- Đánh giá mức độ đáp ứng các yêu cầu môn học Xử lý Ảnh Số.

## 7.2. Hạn chế và hướng phát triển

- Mở rộng bài toán sang phát hiện và nhận dạng đa biển báo đầu-cuối (End-to-End Object Detection với YOLOv8/YOLOv11 kết hợp tăng cường ảnh ban đêm/mưa).
- Bổ sung dữ liệu thực tế cho các lớp hiếm (`< 20` mẫu) tại khu vực TP. Hồ Chí Minh để cân bằng 52 lớp.
- Chuyển đổi mô hình sang định dạng **ONNX / TensorRT / TFLite** để chạy tối ưu trên thiết bị di động hoặc camera hành trình nhúng, tích hợp cảnh báo giọng nói tiếng Việt cho người lái xe máy/ô tô.

---

# CHƯƠNG 8: TÀI LIỆU THAM KHẢO (CHUẨN IEEE)

*(Danh mục tài liệu tham khảo gốc cần trích dẫn đúng định dạng IEEE; sẽ bổ sung thêm các bài báo liên quan trực tiếp đến dataset và mô hình trong quá trình viết báo cáo chi tiết).*

[1] R. C. Gonzalez and R. E. Woods, *Digital Image Processing*, 4th ed. New York, NY, USA: Pearson, 2018.

[2] G. Bradski, "The OpenCV Library," *Dr. Dobb's Journal of Software Tools*, vol. 25, no. 11, pp. 120–123, 2000.

[3] N. Dalal and B. Triggs, "Histograms of oriented gradients for human detection," in *Proc. IEEE Computer Society Conference on Computer Vision and Pattern Recognition (CVPR)*, San Diego, CA, USA, 2005, pp. 886–893.

[4] C. Cortes and V. Vapnik, "Support-vector networks," *Machine Learning*, vol. 20, no. 3, pp. 273–297, Sep. 1995.

[5] K. He, X. Zhang, S. Ren, and J. Sun, "Deep residual learning for image recognition," in *Proc. IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, Las Vegas, NV, USA, 2016, pp. 770–778.

[6] M. Sandler, A. Howard, M. Zhu, A. Zhmoginov, and L.-C. Chen, "MobileNetV2: Inverted residuals and linear bottlenecks," in *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, Salt Lake City, UT, USA, 2018, pp. 4510–4520.

[7] S. M. Pizer et al., "Adaptive histogram equalization and its variations," *Computer Vision, Graphics, and Image Processing*, vol. 39, no. 3, pp. 355–368, Sep. 1987.

[8] J. Canny, "A computational approach to edge detection," *IEEE Transactions on Pattern Analysis and Machine Intelligence*, vol. PAMI-8, no. 6, pp. 679–698, Nov. 1986.

[9] MaiTam, "Vietnamese Traffic Signs Dataset," Kaggle. [Online]. Available: https://www.kaggle.com/datasets/maitam/vietnamese-traffic-signs/data

[10] Bộ Giao thông Vận tải Việt Nam, *Quy chuẩn kỹ thuật quốc gia về báo hiệu đường bộ (QCVN 41:2019/BGTVT)*, Hà Nội, Việt Nam, 2019.

---

# PHỤ LỤC

- **Phụ lục A:** Đường dẫn kho mã nguồn GitHub của nhóm (`vietnam-traffic-sign-recognition`) và hướng dẫn cài đặt môi trường chạy Demo.
- **Phụ lục B:** Bảng ánh xạ đầy đủ 52 lớp biển báo Việt Nam (`classes.txt`, `classes_vie.txt`, `classes_en.txt`, số lượng mẫu từng lớp).
- **Phụ lục C:** Các đoạn mã nguồn tiêu biểu của pipeline tiền xử lý ảnh số và suy luận mô hình.
