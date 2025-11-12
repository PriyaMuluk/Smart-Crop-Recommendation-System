# 🌾 Smart Crop Recommendation System

This project is a **Machine Learning + Flask-based web application** that helps farmers and researchers identify the **best crop to grow** based on soil nutrients (N, P, K, pH) and real-time weather data (temperature, humidity, rainfall).

---

## 🚀 Project Overview

The system uses:
- **OCR (Optical Character Recognition)** to read soil reports (Image, PDF, or Text)
- **Weather API** to fetch real-time weather data
- **Random Forest ML Model** to predict the most suitable crop
- **MongoDB / SQLite** for storing users and feedback
- **PDF Report Generator** for downloadable results

This makes it an end-to-end **smart agriculture solution** combining AI + Data Science + Web Development.

---
## Setup
1. Install Python 3.8+ and Tesseract OCR (`sudo apt-get install tesseract-ocr` or equivalent).
2. Install geocoder: `pip install geocoder`.
3. Set up MongoDB Atlas; update `database.py` with URI.
4. Install dependencies: `pip install -r requirements.txt`.
5. Add Gemini API key in `gemini.py`.
6. Place Kaggle dataset in `data/crop_data.csv`.
7. Train model: `python model.py`.
8. Run: `python app.py`.



## Demo
1. Access `http://localhost:5000`.
2. Sign up/login.
3. Upload a soil report image and enter a location (e.g., Mumbai,IN).
4. View recommendations and submit feedback.



### 2️⃣ Clone the Repository
```bash
git clone https://github.com/<your-username>/crop-recommendation-system.git
cd crop-recommendation-system3️⃣ Create and Activate Virtual Environment
python -m venv venv
venv\Scripts\activate      # On Windows
# source venv/bin/activate # On Linux/Mac


4️⃣ Install Dependencies
pip install -r requirements.txt



5️⃣ Setup Configuration

Update your MongoDB connection URI inside database.py

Add your Gemini API key in gemini.py

Make sure your dataset file Crop_recommendation_realistic.csv is in the data/ folder


6️⃣ Train the Model
python model.py


This will train the Random Forest model and save it as:

data/crop_model.pkl
data/label_encoder.pkl
data/scaler.pkl



7️⃣ Run the Application
python app.py


Then open your browser →
👉 http://127.0.0.1:5000/



## Features

✅ User Login & Signup (MongoDB-based)
✅ Upload Soil Reports in multiple formats (Image, PDF, CSV, Text)
✅ Automatic Data Extraction using OCR
✅ Weather Integration (Open-Meteo API / OpenWeather API)
✅ Crop Recommendation using trained ML model
✅ PDF Downloadable Report for the results
✅ Feedback Section for user comments
✅ Beautiful Responsive UI built with Bootstrap


🧪 Example Output

Uploaded File: soil_test.pdf
Extracted Soil Data: N=90, P=42, K=43, pH=6.8
Weather Data: Temperature=26°C, Humidity=60%, Rainfall=2mm
Predicted Crop: 🌾 Maize


crop-recommendation-system/
│
├── app.py                        # Main Flask application
├── model.py                      # ML model (train + predict)
├── weather.py                    # Fetches real-time weather data
├── database.py                   # Manages users and feedback
├── ocr.py                        # OCR text extraction
│
├── data/
│   ├── Crop_recommendation_realistic.csv
│   ├── crop_model.pkl
│   ├── label_encoder.pkl
│   └── scaler.pkl
│
├── templates/
│   ├── index.html
│   ├── upload.html
│   ├── recommendation.html
│   ├── feedback.html
│   ├── feedback_thanks.html
│   └── pdf_report.html
│
├── static/
│   ├── css/style.css
│   └── images/
│       ├── farm1.jpeg
│       ├── farm3.jpeg
│       └── farm4.jpg
│
├── requirements.txt
├── README.md
└── .gitignore
