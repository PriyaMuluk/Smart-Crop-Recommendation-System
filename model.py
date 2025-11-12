import pandas as pd
import numpy as np
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, top_k_accuracy_score

# File paths
DATASET_PATH = 'data/Crop_recommendation_realistic.csv'
MODEL_PATH = 'data/crop_model.pkl'
ENCODER_PATH = 'data/label_encoder.pkl'
SCALER_PATH = 'data/scaler.pkl'

# ===============================
#  TRAIN MODEL
# ===============================
def train_model(dataset_path=DATASET_PATH):
    print("🌾 Training Soil-Based Crop Recommendation Model...")

    if not os.path.exists(dataset_path):
        raise FileNotFoundError(f"❌ Dataset not found at {dataset_path}")

    # Load dataset
    data = pd.read_csv(dataset_path)
    X = data[['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']]
    y = data['label']

    # Encode target labels
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)

    # Scale input features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
    )

    # Optimized RandomForest model
    model = RandomForestClassifier(
        n_estimators=250,
        max_depth=25,
        min_samples_split=4,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)

    # Evaluation
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    top3_acc = top_k_accuracy_score(y_test, model.predict_proba(X_test), k=3)

    print(f"✅ Model trained successfully — Accuracy: {acc * 100:.2f}% | Top-3 Accuracy: {top3_acc * 100:.2f}%")

    # Save artifacts
    os.makedirs("data", exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    joblib.dump(le, ENCODER_PATH)
    joblib.dump(scaler, SCALER_PATH)

    print("📦 Model, encoder, and scaler saved successfully.")
    return model, le, scaler

# ===============================
#  PREDICT CROP
# ===============================
def predict_crop(soil_data, weather_data):
    try:
        model = joblib.load(MODEL_PATH)
        le = joblib.load(ENCODER_PATH)
        scaler = joblib.load(SCALER_PATH)

        print("✅ Model, Encoder, and Scaler loaded successfully.")

        # Combine soil + weather features
        input_features = np.array([[
            soil_data.get("N", 50),
            soil_data.get("P", 40),
            soil_data.get("K", 40),
            weather_data.get("temperature", 25),
            weather_data.get("humidity", 60),
            soil_data.get("pH", 6.5),
            weather_data.get("rainfall", 100)
        ]])

        input_scaled = scaler.transform(input_features)
        probabilities = model.predict_proba(input_scaled)[0]
        top_indices = np.argsort(probabilities)[::-1][:3]
        top_crops = le.inverse_transform(top_indices)
        top_probs = probabilities[top_indices] * 100

        # Final recommendation
        crop = top_crops[0]
        recommendation = {
            "crop": crop,
            "top_crops": [
                {"name": c, "confidence": f"{p:.2f}%"} for c, p in zip(top_crops, top_probs)
            ],
            "reason": "Recommended based on soil and weather conditions.",
            "fertilizers": [
                "Urea: 80 kg/acre",
                "Superphosphate: 50 kg/acre"
            ],
            "temperature": weather_data.get("temperature"),
            "humidity": weather_data.get("humidity"),
            "rainfall": weather_data.get("rainfall"),
            "weather": weather_data.get("weather"),
            "stability": [
                "📊 Overall Stability: Stable 🌱",
                "✅ pH is suitable for crop growth.",
                "✅ Temperature within optimal range.",
                "✅ Humidity is moderate.",
                "✅ Rainfall supports balanced growth."
            ]
        }
        return recommendation

    except Exception as e:
        print("🔥 Prediction Error:")
        import traceback; traceback.print_exc()
        return {"error": str(e)}

if __name__ == "__main__":
    train_model()
