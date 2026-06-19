import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")
def generate_explanation(url, prediction, confidence):

    status = "Phishing" if prediction == 1 else "Legitimate"

    prompt = f"""
    Analyze this URL:

    URL: {url}

    Prediction: {status}
    Confidence: {confidence}%

    Respond in exactly 2-3 sentences.

    Explain:
    1. Why the URL is classified this way.
    2. Mention the most important phishing indicator.

    Keep the response under 60 words.
    """

    try:

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        print("Gemini Error:", e)

        return (
            "AI explanation temporarily unavailable. "
            "URL analysis completed using ML model and domain checks."
        )