# 🩺 Liver Disease Classification using Machine Learning

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

A Machine Learning project that predicts whether a patient is likely to have liver disease using clinical data. This project demonstrates the complete machine learning pipeline, including data preprocessing, exploratory data analysis (EDA), model training, evaluation, and prediction.

---

## 📖 Overview

Liver disease is a major global health concern. Early diagnosis can significantly improve treatment outcomes. This project uses the **Indian Liver Patient Dataset (ILPD)** to build and compare multiple machine learning classification models for predicting liver disease.

The project is designed for students, researchers, and beginners who want to understand an end-to-end healthcare machine learning project.

---

## ✨ Features

- 📊 Exploratory Data Analysis (EDA)
- 🧹 Data Cleaning & Preprocessing
- 🔍 Feature Selection
- 🤖 Multiple Machine Learning Models
- 📈 Model Performance Comparison
- 📉 Confusion Matrix & Classification Report
- 💾 Model Saving
- 🎯 Real-time Prediction

---

## 📂 Project Structure

```
Liver-Disease-Classification/
│
├── dataset/
│   └── indian_liver_patient.csv
│
├── notebooks/
│   └── Liver_Disease_Classification.ipynb
│
├── models/
│   └── liver_model.pkl
│
├── app.py
├── requirements.txt
├── README.md
└── LICENSE
```

---

## 🗃️ Dataset

**Dataset:** Indian Liver Patient Dataset (ILPD)

### Features

| Feature | Description |
|----------|-------------|
| Age | Patient Age |
| Gender | Male/Female |
| Total Bilirubin | Blood Test Result |
| Direct Bilirubin | Blood Test Result |
| Alkaline Phosphotase | Enzyme Level |
| SGPT | Liver Enzyme |
| SGOT | Liver Enzyme |
| Total Proteins | Protein Level |
| Albumin | Protein Level |
| Albumin & Globulin Ratio | Medical Indicator |

### Target

- **1 → Liver Disease**
- **0 → Healthy**

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- Joblib
- Jupyter Notebook

---

## 🤖 Machine Learning Models

The following models can be used and compared:

- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)
- Support Vector Machine (SVM)
- Naive Bayes
- Gradient Boosting
- XGBoost *(Optional)*

---

## 📈 Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC
- Confusion Matrix

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/AlamNawazSha/Liver-Disease-Classification.git
```

### Go to Project Folder

```bash
cd Liver-Disease-Classification
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

### Run Notebook

```bash
jupyter notebook
```

### Run Python Script

```bash
python app.py
```

---

## 📊 Workflow

```
Dataset
   │
   ▼
Data Cleaning
   │
   ▼
Exploratory Data Analysis
   │
   ▼
Feature Engineering
   │
   ▼
Train/Test Split
   │
   ▼
Model Training
   │
   ▼
Model Evaluation
   │
   ▼
Save Best Model
   │
   ▼
Prediction
```

---

## 📸 Results

Example Prediction

```
Input:

Age = 45
Gender = Male
Total Bilirubin = 2.5
Albumin = 3.2
...

Prediction:

✅ Liver Disease Detected
```

or

```
✅ Healthy
```

---

## 🚀 Future Improvements

- Streamlit Web App
- Flask API
- Hyperparameter Tuning
- Explainable AI (SHAP/LIME)
- Docker Deployment
- Cloud Deployment (AWS, Azure, Render)
- Deep Learning Models

---

## 📦 Requirements

```text
Python >= 3.10

numpy
pandas
matplotlib
seaborn
scikit-learn
joblib
jupyter
```

Install:

```bash
pip install -r requirements.txt
```

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create your feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push to GitHub

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 👨‍💻 Author

**Alam Nawaz Sha**

🎓 MCA Student | AI & Machine Learning Enthusiast

**GitHub:** https://github.com/AlamNawazSha

---

## ⭐ Show Your Support

If you like this project,

⭐ Star this repository

🍴 Fork this repository

📢 Share it with your friends

---

## 📜 License

This project is licensed under the MIT License.

---

# ❤️ Built with Python, Machine Learning & Healthcare AI
