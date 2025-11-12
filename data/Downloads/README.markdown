# Spam-Detection-Web-App
📧 **Spam Detection using Machine Learning**

A machine learning project that classifies SMS messages as **Spam** or **Ham (Not Spam)**. This project demonstrates an end-to-end text classification pipeline, including text preprocessing, feature extraction, model training, and a Flask-based web API for real-time predictions.

---

## 🚀 Features
- **Text Preprocessing**: Cleaning, tokenization, and stopword removal for SMS messages.
- **Feature Extraction**: Converts text to numerical features using **TF-IDF**.
- **Multiple ML Models**: Supports Logistic Regression, Naive Bayes, Random Forest, and Support Vector Machine.
- **Model Evaluation**: Measures performance with accuracy, precision, recall, and F1-score.
- **Model Persistence**: Saves and loads trained models for deployment.
- **Flask API**: Web interface for real-time spam detection.

---

## 📂 Project Structure
```
sms_project/
├── app.py                  # Flask app for the web API
├── data/                   # Dataset storage (excluded by .gitignore)
│   └── spam.csv           # Dataset (not included)
├── logs/                   # Log files
│   └── spam_detection.log # Application logs
├── static/                 # Static files for Flask app
│   └── style.css          # CSS for web interface
├── templates/              # HTML templates for Flask app
│   ├── error.html         # Error page
│   ├── index.html         # Main page
│   └── performance.html   # Model performance page
├── models/                 # Saved models (excluded by .gitignore)
│   └── spam_model.pkl     # Trained model (not included)
├── .gitignore              # Ignore sensitive files
├── LICENSE                 # MIT License
├── requirements.txt         # Python dependencies
├── train.py                # Script to train the model
├── predict.py              # Script to test predictions
├── sample_data.txt         # Sample messages for testing
├── README.md               # Project documentation
```

---

## 📊 Dataset
This project uses the **SMS Spam Collection Dataset** from Kaggle.  
➡️ **Download**: [SMS Spam Collection Dataset](https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset)

**Setup Instructions**:
1. Download the dataset from Kaggle (requires a Kaggle account).
2. Place the downloaded file (e.g., `SMSSpamCollection`) in the `sms_project/data/` folder.
3. Rename the file to `spam.csv` or update the file path in `train.py` to match the downloaded filename.
4. Ensure the dataset has two columns: `label` (values: `spam` or `ham`) and `message` (text of the SMS).

⚠️ **Note**: The dataset is **not included** in this repository due to licensing restrictions. You must download it yourself to train or test the model.

---

## 🛠️ Installation
1. **Clone the repository**:
   ```bash
   git clone https://github.com/PriyaMuluk/Spam-Detection-Web-App.git
   cd sms_project
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ Usage
1. **Train the Model**:
   ```bash
   python train.py
   ```
   This will:
   - Load the dataset from `sms_project/data/spam.csv`.
   - Preprocess and vectorize messages.
   - Train the model and save it to `sms_project/models/spam_model.pkl`.

   **Note**: If `data/spam.csv` is missing, the script will raise an error with instructions.

2. **Make Predictions**:
   Test the model with a single message:
   ```bash
   python predict.py "Congratulations! You have won a free ticket."
   ```
   **Example Output**:
   ```
   Prediction: SPAM
   ```

   **Test with Sample Data**:
   Use the provided `sample_data.txt` for testing:
   ```plaintext
   ham,Hey, are we meeting for lunch today?
   spam,Win a $1000 gift card now! Click here: bit.ly/xyz
   ham,Can you send me the report by EOD?
   spam,Free iPhone! Claim now at freeiphonexyz.com
   ```

3. **Run Flask API**:
   ```bash
   python app.py
   ```
   - Visit `http://127.0.0.1:5000/` to access the web interface.
   - Use the API endpoint for predictions:
     ```bash
     curl -X POST -H "Content-Type: application/json" -d '{"message":"Win a free iPhone!"}' http://127.0.0.1:5000/predict
     ```

   **Troubleshooting**:
   - Ensure `flask` is installed (`pip install flask`).
   - Verify that `sms_project/models/spam_model.pkl` exists or train a new model using `python train.py`.
   - Check that the Flask server is running on an available port.

---

## 📈 Example Results
- **Accuracy**: ~97%
- **Precision**: ~96%
- **Recall**: ~95%
- **F1-score**: ~95%

*Note*: Results may vary based on preprocessing steps and the chosen model.

---

## 📌 Requirements
- **Python**: 3.8 or higher
- **Dependencies**:
  - `scikit-learn`
  - `pandas`
  - `numpy`
  - `flask`
  - `xgboost` (optional, for advanced models)
  - `joblib`

Install all dependencies using:
```bash
pip install -r requirements.txt
```

**Sample `requirements.txt`**:
```plaintext
scikit-learn==1.3.2
pandas==2.0.3
numpy==1.24.3
flask==2.3.2
xgboost==2.0.3
joblib==1.3.2
```

---

## 🧪 Test Without Dataset
You can test the model using the provided `sample_data.txt` or by passing a single message to `predict.py`. This allows you to verify functionality without the dataset, provided a pre-trained model (`sms_project/models/spam_model.pkl`) is available.

⚠️ **Note**: This repository does **not** include the pre-trained model due to potential licensing restrictions with the dataset. Run `python train.py` to generate the model after setting up the dataset.

---

## 📖 References
- [SMS Spam Collection Dataset](https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset)
- [scikit-learn Documentation](https://scikit-learn.org)

---

## 🙌 Author
Developed by **Priya Dhanaji Muluk**  
📧 Connect via GitHub: [PriyaMuluk](https://github.com/PriyaMuluk)  
Raise issues in the repository: [Issues](https://github.com/PriyaMuluk/Spam-Detection-Web-App/issues)

---

## 📝 License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## 🛠️ Troubleshooting
- **Dataset not found**: Ensure `sms_project/data/spam.csv` exists and matches the expected format (two columns: `label` and `message`).
- **Model not found**: Run `python train.py` to generate `sms_project/models/spam_model.pkl`.
- **Dependency issues**: Verify all packages are installed (`pip install -r requirements.txt`).
- **Flask errors**: Ensure `flask` is installed and the server is running on an available port (default: 5000).

For additional help, open an issue in the repository or check the [scikit-learn documentation](https://scikit-learn.org).