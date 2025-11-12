import pandas as pd
import joblib

def detect_anomalies(model_path, data_path):
    model = joblib.load(model_path)
    df = pd.read_csv(data_path)
    predictions = model.predict(df)
    df['anomaly'] = predictions
    anomalies = df[df['anomaly'] == -1]
    print(f"Detected {len(anomalies)} anomalies")
    anomalies.to_csv("data/processed/NSL-KDD_dummy.csv", index=False)

if __name__ == "__main__":
    detect_anomalies("models/isolation_forest.pkl", "data/processed/cleaned_data.csv")
