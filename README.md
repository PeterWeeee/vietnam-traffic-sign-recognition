# Vietnam Traffic Sign Recognition 🚦🇻🇳
**Ứng dụng nhận dạng biển báo giao thông Việt Nam**

A computer vision and deep learning project for classifying Vietnamese road traffic signs (e.g., *Stop / Dừng lại*, *No Left Turn / Cấm rẽ trái*, *Speed Limits / Giới hạn tốc độ*, regulatory, warning, and informational signs), featuring an interactive web demo for image upload and an extension for a simulated motorbike/car dashcam feed.

---

## 📌 Project Overview

- **Topic:** Vietnam Traffic Sign Recognition (*Nhận dạng biển báo giao thông đường bộ Việt Nam*)
- **Task:** Image Recognition & Multi-class Classification
- **Dataset:** [Vietnamese Traffic Signs on Kaggle](https://www.kaggle.com/datasets/maitam/vietnamese-traffic-signs/data)
- **Core Application:** Web demo allowing users to upload traffic sign images and receive real-time classification predictions with confidence scores and Vietnamese sign descriptions.
- **Extension:** Simulated dashcam / motorbike camera pipeline (*camera xe máy / xe hơi giả lập*) processing video frames or sequential street images to detect/crop regions of interest and classify traffic signs in motion.

---

## 🏗️ Repository Structure

```text
vietnam-traffic-sign-recognition/
├── data/
│   └── README.md               # Kaggle dataset download & extraction instructions
├── docs/                       # Course requirements, outline, and project documentation
├── models/                     # Saved model weights (.pt, .pth, .h5 - gitignored)
├── notebooks/                  # Exploratory data analysis (EDA) & training experiments
├── src/                        # Preprocessing, feature extraction, model & inference code
├── web/                        # Web demo (upload UI + simulated dashcam mode)
├── .gitignore
├── README.md
└── requirements.txt
```

---

## 🧠 Planned Pipeline & Architecture

1. **Image Preprocessing (`src/`):**
   - Resize, color-space normalization (RGB / HSV / YCrCb), contrast enhancement (CLAHE), noise filtering, and data augmentation (rotation, brightness/contrast jitter, perspective shift) to handle outdoor lighting and weather conditions in Vietnam.
2. **Feature Extraction & Classification (`src/`, `notebooks/`):**
   - Baseline comparison: Classical Digital Image Processing features (HOG, color histograms, SIFT/ORB + SVM/Random Forest) vs. Deep Learning CNN / Transfer Learning (ResNet, MobileNet, EfficientNet).
   - Evaluation via Accuracy, Precision, Recall, Macro F1-Score, and Confusion Matrix.
3. **Web Demo & Simulated Camera (`web/`):**
   - **Image Upload Mode:** Upload a traffic sign image → preprocess → predict sign class, confidence score, and traffic law meaning.
   - **Simulated Dashcam / Motorbike Camera Mode:** Replay dashcam video or frame sequences with ROI localization / sliding window or contour/color-based candidate proposal + classifier overlay.

---

## 📊 Dataset Setup

This repository does **not** track raw dataset archives or images in Git.

1. Download the dataset from Kaggle:
   - [https://www.kaggle.com/datasets/maitam/vietnamese-traffic-signs/data](https://www.kaggle.com/datasets/maitam/vietnamese-traffic-signs/data)
2. Extract your local WinRAR archive (`archive.rar` / `archive.zip`) into `data/raw/`.
3. See [`data/README.md`](data/README.md) for detailed instructions and expected folder structure.

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/vietnam-traffic-sign-recognition.git
cd vietnam-traffic-sign-recognition
```

### 2. Create a virtual environment & install dependencies
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux / macOS:
# source .venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Prepare data & run (once modules are implemented)
- Place extracted dataset in `data/raw/` (see [`data/README.md`](data/README.md)).
- Explore & train in `notebooks/` or `src/`.
- Launch the web demo from `web/` (e.g., `streamlit run web/app.py` or `uvicorn web.app:app --reload`).

---

## 🗺️ Roadmap

- [x] Repository setup, project structure, and dataset documentation
- [ ] Dataset EDA, class distribution analysis, and preprocessing pipeline
- [ ] Baseline classical DIP + ML model & CNN / Transfer Learning training
- [ ] Model evaluation, error analysis, and weight export (`models/`)
- [ ] Web demo for image upload & sign prediction (`web/`)
- [ ] Simulated motorbike/car dashcam extension (`web/` + `src/`)

---

## 📄 License & Course Context

Developed as a Digital Image Processing (*Xử lý ảnh số*) group project (Group 08).
