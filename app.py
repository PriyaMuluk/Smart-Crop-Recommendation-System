from flask import Flask, render_template, request, redirect, url_for, session, make_response
import traceback
import os
import re
import json
import pdfkit
import pandas as pd
import pytesseract
from PIL import Image
import fitz  # PyMuPDF
from datetime import datetime

import ocr
import weather
import database
import model

app = Flask(__name__)
app.secret_key = "your_secret_key_123"

# ===============================
# Helper Function — Extract NPK and pH from Text
# ===============================
def extract_soil_data_from_text(text):
    text = text.lower()
    soil_data = {"N": 50, "P": 40, "K": 40, "pH": 6.5}

    patterns = {
        "N": r"n\s*[:=]?\s*(\d+\.?\d*)",
        "P": r"p\s*[:=]?\s*(\d+\.?\d*)",
        "K": r"k\s*[:=]?\s*(\d+\.?\d*)",
        "pH": r"ph\s*[:=]?\s*(\d+\.?\d*)"
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, text)
        if match:
            soil_data[key] = float(match.group(1))
    return soil_data

# ===============================
# Routes
# ===============================

@app.route('/')
def index():
    return render_template('index.html')

# ---------------- Signup ----------------
@app.route('/signup', methods=['POST'])
def signup():
    username = request.form['username']
    password = request.form['password']
    if database.add_user(username, password):
        print(f"✅ New user registered: {username}")
        return render_template('index.html', success="Account created successfully! Please log in.")
    print(f"⚠️ Signup failed — username already exists: {username}")
    return render_template('index.html', error="Username already exists.")

# ---------------- Login ----------------
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    if database.validate_user(username, password):
        session['username'] = username
        print(f"✅ Login successful for user: {username}")
        return redirect(url_for('upload'))
    print(f"❌ Login failed for user: {username}")
    return render_template('index.html', error="Invalid username or password.")

# ---------------- Upload Soil Report ----------------
@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if 'username' not in session:
        return redirect(url_for('index'))

    if request.method == 'POST':
        file = request.files['soil_report']
        location = request.form['location']
        username = session.get('username', 'Unknown User')

        print("\n==============================")
        print(f"👤 User: {username}")
        print(f"📂 Uploaded file: {file.filename}")
        print(f"📍 Location: {location}")
        print("==============================")

        filename = file.filename.lower()
        ext = os.path.splitext(filename)[1]
        soil_data = None

        try:
            # File Type Detection
            if ext in ['.jpg', '.jpeg', '.png']:
                print("🖼️ Image detected — extracting via OCR...")
                image = Image.open(file.stream)
                text = pytesseract.image_to_string(image)
                soil_data = extract_soil_data_from_text(text)

            elif ext == '.pdf':
                print("📄 PDF detected — reading via PyMuPDF...")
                pdf_text = ""
                pdf = fitz.open(stream=file.read(), filetype="pdf")
                for page in pdf:
                    pdf_text += page.get_text("text")
                soil_data = extract_soil_data_from_text(pdf_text)

            elif ext == '.csv':
                print("📊 CSV detected — reading via pandas...")
                df = pd.read_csv(file)
                soil_data = {
                    "N": float(df.iloc[0, 0]),
                    "P": float(df.iloc[0, 1]),
                    "K": float(df.iloc[0, 2]),
                    "pH": float(df.iloc[0, 3])
                }

            elif ext == '.txt':
                print("📜 Text file detected — parsing text...")
                text = file.read().decode("utf-8")
                soil_data = extract_soil_data_from_text(text)

            else:
                return "❌ Unsupported file format. Please upload an image, PDF, CSV, or TXT.", 400

            if not soil_data:
                return "❌ Error: Could not extract soil data.", 400

            print(f"✅ Extracted Soil Data: {soil_data}")

            # 🌦️ Fetch Weather Data
            print("🌦️ Fetching weather data...")
            weather_data = weather.get_weather_data(location)
            print(f"✅ Weather Data: {weather_data}")

            # 🤖 Predict Crop
            print("🤖 Predicting best crop...")
            recommendation = model.predict_crop(soil_data, weather_data)
            print(f"🌾 Final Recommendation: {recommendation}")

            return render_template(
                'recommendation.html',
                recommendation=recommendation,
                soil_data=soil_data
            )

        except Exception as e:
            print("🔥 Error Traceback 🔥")
            traceback.print_exc()
            return f"Error processing request: {str(e)}", 500

    return render_template('upload.html')

# ---------------- PDF Download ----------------
@app.route('/download_pdf', methods=['POST'])
def download_pdf():
    try:
        recommendation = json.loads(request.form['recommendation'])
        soil_data = json.loads(request.form['soil_data'])

        rendered_html = render_template('pdf_report.html', recommendation=recommendation, soil_data=soil_data)

        # Path to wkhtmltopdf on Windows
        path_wkhtmltopdf = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
        config = pdfkit.configuration(wkhtmltopdf=path_wkhtmltopdf)

        username = session.get('username', 'user')
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
        filename = f"{username}_Crop_Report_{timestamp}.pdf"

        pdf = pdfkit.from_string(rendered_html, False, configuration=config)

        response = make_response(pdf)
        response.headers['Content-Type'] = 'application/pdf'
        response.headers['Content-Disposition'] = f'attachment; filename={filename}'
        return response

    except Exception as e:
        print(f"❌ Error generating PDF: {str(e)}")
        traceback.print_exc()
        return f"Error generating PDF: {str(e)}", 500

# ---------------- Feedback ----------------
@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if 'username' not in session:
        return redirect(url_for('index'))

    if request.method == 'POST':
        rating = request.form['rating']
        comment = request.form['comment']
        database.save_feedback(session['username'], rating, comment)
        print(f"💬 Feedback from {session['username']}: Rating={rating}, Comment='{comment}'")
        return render_template('feedback_thanks.html', username=session['username'])

    return render_template('feedback.html')

# ---------------- Logout ----------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

# ===============================
# Run App
# ===============================
if __name__ == '__main__':
    print("🚀 Starting Flask Crop Recommendation System...")
    app.run(debug=True)
