from urllib.parse import urlparse
from datetime import datetime
import whois


def get_domain_age(url):

    try:
        domain = urlparse(url).netloc.replace("www.", "")

        info = whois.whois(domain)

        creation_date = info.creation_date

        if isinstance(creation_date, list):
            creation_date = creation_date[0]

        if creation_date:

            # Remove timezone if present
            creation_date = creation_date.replace(tzinfo=None)

            age_days = (
                datetime.now() - creation_date
            ).days

            return {
                "domain": domain,
                "age_days": age_days
            }

        return {
            "domain": domain,
            "age_days": "Unknown"
        }

    except Exception as e:

        print("WHOIS Error:", e)

        return {
            "domain": domain,
            "age_days": "Unknown"
        }