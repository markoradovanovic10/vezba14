import re

email = "toma90@gmail.com"

pattern = r"^[A-Za-z0-9]+@[A-Za-z0-9]+\.[A-Za-z]{2,3}$"

if re.match(pattern, email):
    print("Valid email")
else:
    print("Invalid email")