# Phishing Website Detection Using HTML Content Features

This project aims to detect phishing websites using **HTML content-based features**. Unlike many traditional methods that rely on URL characteristics, this project focuses on **structural and semantic analysis** of webpages to identify phishing patterns using **machine learning**.

---

## Objective

Phishing websites often mimic legitimate websites to steal sensitive information. This project:

- Extracts meaningful HTML features from webpages
- Trains multiple ML classifiers to detect phishing pages
- Deploys an interactive web application for real-time detection

---

## Approach

1. **Data Collection**
   - Legitimate URLs collected from **Tranco** (_tranco-list.eu_)
   - Phishing URLs collected from **PhishTank** (_phishtank.org_)
   - HTML pages scraped using `requests` and parsed with `BeautifulSoup`
   - Saved locally in `mini_dataset/` for further analysis

2. **Feature Extraction**
   - **43 content-based features** extracted from HTML, including:
     - **Structural:** `<title>`, `<form>`, `<iframe>`, `<footer>`, `<nav>`
     - **Input fields:** text, password, email, hidden, buttons
     - **Media:** images, videos, audio, pictures, sources
     - **Textual:** page length, title length, `<h1>`, `<h2>`, `<h3>`
     - **Tables and links:** number of rows, headers, paragraphs, anchors
   - Features stored in a **Pandas DataFrame** with optional labels for supervised learning

3. **Machine Learning**
   - Dataset: **4,041 webpages** (1,142 legitimate, 2,899 phishing)
   - Models trained and evaluated:
     - Gaussian Naive Bayes (NB)
     - Support Vector Machine (SVM)
     - Decision Tree (DT)
     - Random Forest (RF)
     - AdaBoost (AB)
     - Neural Network (MLP)
     - K-Nearest Neighbors (KNN)
   - **K-Fold Cross Validation (K=5)**
   - Metrics computed: **Accuracy, Precision, Recall**
   - Comparative results visualized with bar charts

4. **Deployment**
   - Interactive **Streamlit Web App**
   - Features:
     - Model selection (NB, SVM, DT, RF, AB, NN, KNN)
     - Real-time URL input for phishing detection
     

---

## 📂 Project Structure
Phishing-Website-Detection/
│
├── mini_dataset/                # Scraped HTML pages
├── features.py                  # HTML feature functions
├── feature_extraction.py        # Create vectors & DataFrame
├── machine_learning.py          # ML training & evaluation
├── app.py                       # Streamlit web app
├── labels.csv                   # Optional labels
└── README.md



---

## Dependencies

- Python 3.8+
- `pandas`
- `numpy`
- `scikit-learn`
- `requests`
- `beautifulsoup4`
- `matplotlib`
- `streamlit`






## 👩‍💻 Author

Pooja Puri  
M.Tech – Artificial Intelligence & Data Science  
CDAC , Noida
