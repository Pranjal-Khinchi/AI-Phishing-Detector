from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from services.ssl_checker import check_ssl
from services.trusted_domains import is_trusted_domain
from services.domain_checker import get_domain_age
from services.phishing_detector_v2 import extract_features_v2
from services.model_service_v2 import predict_url_v2
from services.gemini_service import generate_explanation

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class URLRequest(BaseModel):
    url: str

@app.get("/")
def home():
    return {
        "message": "AI Phishing Detector Running"
    }

@app.post("/scan")

def scan_url(data: URLRequest):
    if (
        not data.url.startswith("http://")
        and
        not data.url.startswith("https://")   
    ):
        data.url = "https://" + data.url

    print("URL:", data.url)
    print("TRUSTED CHECK:", is_trusted_domain(data.url))
    if is_trusted_domain(data.url):

        prediction = 0
        confidence = 99.99

    else:

        features = extract_features_v2(data.url)

        prediction, confidence = predict_url_v2(features)

    domain_info = get_domain_age(data.url)
    ssl_info = check_ssl(data.url)

    explanation = generate_explanation(
        data.url,
        prediction,
        confidence
    )


    age_days = domain_info["age_days"]

    if prediction == 1:

        if(
            ssl_info["ssl_valid"] 
            and isinstance(age_days, int)
            and age_days > 365
        ):
            risk_level = "Medium"

        else:
            risk_level = "High"    

    else:

        if not ssl_info["ssl_valid"]:
            risk_level = "Medium"

        elif isinstance(age_days, int):
            if age_days < 30:
                risk_level = "High"

            elif age_days < 180:
                risk_level = "Medium"

            else:
                risk_level = "Low"

        else:
            risk_level = "Medium"            
                 

    return {
        "url": data.url,
        "prediction": "Phishing" if prediction == 1 else "Legitimate",
        "confidence": confidence,
        "domain_age_days": age_days,
        "risk_level": risk_level,
        "ssl_valid": ssl_info["ssl_valid"],
        "ssl_issuer": ssl_info["issuer"],
        "explanation": explanation
    }