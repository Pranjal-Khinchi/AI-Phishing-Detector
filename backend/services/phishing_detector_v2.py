from urllib.parse import urlparse
import re

def extract_features_v2(url):

    parsed = urlparse(url)

    suspicious_words = [
        "login",
        "secure",
        "verify",
        "account",
        "bank",
        "paypal",
        "update",
        "signin"
    ]

    shortening_services = [
        "bit.ly",
        "tinyurl",
        "goo.gl",
        "t.co"
    ]

    domain = parsed.netloc

    features = {
        "url_length": len(url),
        "domain_length": len(domain),
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "num_digits": sum(c.isdigit() for c in url),
        "has_https": 1 if url.startswith("https://") else 0,
        "has_at": 1 if "@" in url else 0,
        "num_subdomains": max(0, domain.count(".") - 1),
        "suspicious_keywords": sum(
            word in url.lower()
            for word in suspicious_words
        ),
        "is_shortened": 1 if any(
            short in url.lower()
            for short in shortening_services
        ) else 0
    }

    return list(features.values())