from flask import Flask, jsonify
import pandas as pd
import joblib

app = Flask(__name__)
model = joblib.load("../models/isolation_forest.pkl")

@app.route("/detect", methods=["GET"])
def detect():
    df = pd.read_csv("../data/processed/cleaned_data.csv")
    predictions = model.predict(df)
    anomalies = df[predictions == -1]
    return jsonify({
        "anomalies_detected": len(anomalies),
        "sample_anomaly": anomalies.head(1).to_dict(orient="records")
    })

if __name__ == "__main__":
    app.run(debug=True)
