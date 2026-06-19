# test_ssl.py

from services.ssl_checker import check_ssl

print(check_ssl("https://www.flipkart.com"))
print(check_ssl("https://github.com"))
print(check_ssl("https://google.com"))