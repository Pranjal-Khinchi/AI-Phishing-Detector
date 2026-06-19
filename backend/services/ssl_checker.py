import ssl
import socket
from urllib.parse import urlparse


def check_ssl(url):

    try:

        domain = urlparse(url).netloc

        if not domain:
            return {
                "ssl_valid": False,
                "issuer": "Unknown"
            }

        context = ssl.create_default_context()

        with socket.create_connection((domain, 443), timeout=5) as sock:

            with context.wrap_socket(
                sock,
                server_hostname=domain
            ) as secure_sock:

                cert = secure_sock.getpeercert()

                issuer = dict(
                    x[0]
                    for x in cert["issuer"]
                )["organizationName"]

                return {
                    "ssl_valid": True,
                    "issuer": issuer
                }

    except Exception:

        return {
            "ssl_valid": False,
            "issuer": "Unknown"
        }