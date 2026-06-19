from urllib.parse import urlparse

TRUSTED_DOMAINS = [
    "google.com",
    "github.com",
    "youtube.com",
    "amazon.com",
    "amazon.in",
    "microsoft.com",
    "linkedin.com",
    "stackoverflow.com",
    "openai.com",
    "facebook.com",
    "instagram.com",
    "x.com",
    "flipkart.com",
    "myntra.com",
    "paytm.com",
    "phonepe.com",
    "leetcode.com",
    "geeksforgeeks.org",
    "irctc.co.in",
    "hdfcbank.com",
    "icicibank.com",
    "axisbank.com",
    "chatgpt.com",
    "whatsapp.com",
    "discord.com",
    "twitter.com",
    "reddit.com",
    "wikipedia.org"
]

def is_trusted_domain(url):

    try:
        domain = urlparse(url).netloc.lower()

        domain = domain.replace("www.", "")

        return any(
            domain == trusted
            or domain.endswith("." + trusted)
            for trusted in TRUSTED_DOMAINS
        )

    except Exception:
        return False
