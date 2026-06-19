import joblib

model = joblib.load("models/phishing_model_v2.pkl")

def predict_url_v2(features):

    prediction = model.predict([features])[0]

    confidence = round(
        max(model.predict_proba([features])[0]) * 100,
        2
    )

    return prediction, confidence