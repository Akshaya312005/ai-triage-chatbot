# ml_train_and_predict.py
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier

DATA_PATH = "data.csv"
MODEL_PATH = "risk_model.joblib"

def train_and_save_model():
    data = pd.read_csv(DATA_PATH)
    X = data[["age","hr","spo2","temp_c","rr","chest_pain","breathlessness","comorbidity"]]
    y = data["label_risk"]
    # small dataset -> use RandomForest for robustness
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    joblib.dump(model, MODEL_PATH)
    print("Model trained and saved to:", MODEL_PATH)
    return model

def load_model():
    try:
        model = joblib.load(MODEL_PATH)
        return model
    except:
        return train_and_save_model()

def get_risk_score(model, sample_dict):
    # sample_dict keys must match features
    df = pd.DataFrame([sample_dict], columns=["age","hr","spo2","temp_c","rr","chest_pain","breathlessness","comorbidity"])
    prob = model.predict_proba(df)[0][1]  # probability of class 1
    return float(prob * 100)  # 0-100

if __name__ == "__main__":
    m = load_model()
    sample = {"age":65,"hr":110,"spo2":88,"temp_c":37.8,"rr":24,"chest_pain":1,"breathlessness":1,"comorbidity":1}
    score = get_risk_score(m, sample)
    print(f"Risk Score: {score:.1f}")
