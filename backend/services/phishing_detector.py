from urllib.parse import urlparse

def extract_features(url):

    sensitive_words = [
        "login",
        "secure",
        "verify",
        "account",
        "bank",
        "paypal",
        "update",
        "signin"
    ]

    parsed = urlparse(url)

    features = [
        len(url),                                    # url_length
        1 if "." in parsed.netloc else 0,            # valid_url
        1 if "@" in url else 0,                      # at_symbol
        sum(word in url.lower() for word in sensitive_words), # sensitive_words_count
        len(parsed.path),                            # path_length
        1 if url.startswith("https://") else 0,      # isHttps
        url.count("."),                              # nb_dots
        url.count("-"),                              # nb_hyphens
        url.count("&"),                              # nb_and
        url.lower().count("or"),                     # nb_or
        url.lower().count("www"),                    # nb_www
        url.lower().count("com"),                    # nb_com
        url.count("_")                               # nb_underscore
    ]

    return features