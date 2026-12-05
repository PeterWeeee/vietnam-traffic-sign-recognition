# Dataset Setup — Vietnamese Traffic Signs

This directory holds dataset documentation and local (gitignored) dataset files.
**Do not commit raw images or compressed archives (`*.rar`, `*.zip`) to Git.**

## 1. Dataset Source

- **Name:** Vietnamese Traffic Signs
- **Kaggle URL:** https://www.kaggle.com/datasets/maitam/vietnamese-traffic-signs/data
- **Task:** Multi-class image classification of Vietnamese road signs (e.g., stop, no left turn, speed limit, warning, and prohibitory signs).

## 2. Placing and Extracting the Local `archive` File

If you already downloaded the dataset locally as a WinRAR archive named `archive` (e.g. `archive.rar` or `archive.zip`):

1. Create `data/raw/` (if it does not exist yet).
2. Extract the contents of `archive` into `data/raw/` using WinRAR, 7-Zip, or PowerShell:
   ```text
   vietnam-traffic-sign-recognition/
   └── data/
       ├── README.md
       └── raw/
           └── <extracted dataset folders / images / labels>
   ```
3. Verify that `data/raw/` and any `data/archive*` files are ignored by `git status` before committing changes (configured in the root `.gitignore`).

## 3. Sharing the Dataset Within the Team

Because Kaggle archives exceed recommended Git repository limits and bloat Git history, share `archive` via:
- Direct Kaggle download link above, or
- A shared team Google Drive / OneDrive link (kept outside Git).
