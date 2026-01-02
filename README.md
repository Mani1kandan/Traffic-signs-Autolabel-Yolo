# Traffic Signs Auto-Labeling & YOLO Detection 🚦

This project automates **traffic sign dataset creation and detection** using:
- Web scraping (Getty Images)
- Optional GPU-based auto-labelling
- YOLOv8 for training & inference

Designed for **resume projects, research, and rapid dataset generation**.

---

##  Features

- Scrape traffic sign images from Getty Images
- Auto-label images using GroundedSAM (GPU required)
- Train YOLOv8 on custom traffic sign datasets
- Export YOLO-formatted labels
- CPU-friendly training & inference

---

## Project Structure

Traffic-signs-Autolabel-Yolo/
├── dataset.yaml              # YOLO dataset configuration
├── README.md                 # Project documentation
├── requirements.txt          # Python dependencies
│
├── dataset/
│   ├── split_dataset.py      # Train/val/test split utility
│   └── __init__.py
│
├── scraping/
│   ├── image_scrapper.py     # GettyImages scraper
│   └── __init__.py
│
├── labelling/
│   ├── auto_label.py         # Auto-labeling using Grounded SAM
│   └── __init__.py
│
├── scripting/
│   ├── run_scraping.py       # Run image scraping
│   ├── run_split.py          # Run dataset split
│   ├── run_autolabel.py      # Run auto-labeling
│   └── __init__.py
│
└── yolo/
    ├── train.py              # YOLO training script
    └── predict.py            # YOLO inference script




---

## Auto-Labelling Requirements (IMPORTANT)

Auto-labelling uses **Grounded DINO + SAM**, which:

- Does **NOT work reliably on Windows CPU**
- Requires **GPU**
- Recommended to run on **Google Colab (Free GPU)**

➡️ If you do not need auto-labelling, you can **skip this step** and train YOLO directly.

---

🚀 How to Run the Project (Step-by-Step)
1️⃣ Prerequisites

Python 3.9 – 3.10

Google Chrome (installed)

ChromeDriver matching your Chrome version
👉 Download from: https://chromedriver.chromium.org/downloads

After downloading:

Place chromedriver.exe inside:

webdriver/chromedriver.exe


(or update the path inside run_scraping.py)

2️⃣ Create Virtual Environment & Install Dependencies
python -m venv traffic_signs_env
traffic_signs_env\Scripts\activate   # Windows
pip install -r requirements.txt

3️⃣ Configure Image Scraping

Open:

scripting/run_scraping.py


Update:

CLASS_NAMES = ["Stop_Sign", "Speed_Limit", "No_Entry"]
NUM_IMAGES = 300   # Number of images per class


📌 You can add multiple traffic sign classes.

4️⃣ Run Image Scraper (Getty Images)
python -m scripting.run_scraping


📂 Output:

data/raw/images/
├── Stop_Sign/
├── Speed_Limit/
└── No_Entry/

5️⃣ Auto-Label Images (⚠️ GPU Required)

Auto-labeling uses Grounded SAM + Florence-2, which requires GPU.

✅ Recommended:

Google Colab (Free GPU)

OR Local machine with CUDA-enabled NVIDIA GPU

Run:

python -m scripting.run_autolabel


📂 Output:

data/labeled/
├── images/
└── labels/


❌ CPU-only systems may fail due to flash-attn and transformer dependencies.

6️⃣ Split Dataset (Train / Validation)

Run:

python -m scripting.run_split


📂 Output:

data/splits/
├── train/
├── val/

7️⃣ Configure YOLO Dataset

Edit:

dataset.yaml


Example:

path: data/splits
train: train/images
val: val/images

names:
  0: Stop_Sign
  1: Speed_Limit
  2: No_Entry


⚠️ Class names must match the classes used in run_scraping.py.

8️⃣ Train YOLOv8
python yolo/train.py


📂 Output:

runs/traffic_signs/weights/best.pt

9️⃣ Run Inference
python yolo/predict.py


📂 Output:

runs/predict/

