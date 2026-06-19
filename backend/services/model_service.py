import joblib

model = joblib.load("models/phishing_model.pkl")

def predict_url(features):

    prediction = model.predict([features])[0]

    confidence = round(
        max(model.predict_proba([features])[0]) * 100,
        2
    )

    return prediction, confidence