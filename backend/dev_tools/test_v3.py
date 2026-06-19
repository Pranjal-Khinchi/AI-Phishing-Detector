import joblib

model = joblib.load(
    "models/phishing_model_v3.pkl"
)

vectorizer = joblib.load(
    "models/tfidf_vectorizer.pkl"
)

urls = [
    "https://google.com",
    "https://github.com",
    "https://youtube.com",
    "https://paypal-secure-login123.com",
    "https://verify-bank-login-now.com"
]

for url in urls:

    X = vectorizer.transform([url])

    prediction = model.predict(X)[0]

    confidence = round(
        max(model.predict_proba(X)[0]) * 100,
        2
    )

    print("\nURL:", url)
    print("Prediction:", prediction)
    print("Confidence:", confidence)