import re

ourNumber = "12345"

pattern = r"^\d+$"

if re.match(pattern, ourNumber):
    print("The number is valid.")
else:
    print("The number is not valid.")

semtence = "I love python"

pettern_a = r"^[A-Za-z\s]+$"

if re.match(pettern_a, semtence):
    print("The sentence is valid.")
else:
    print("The sentence is not valid.")

upper = "Today will rain"

pattern_b = r"^[A-Z]"

if re.match(pattern_b, upper):
    print("The first letter is capital.")
else:
    print("The first letter is not capital.")

phoneNumber = "382605555333"

pattern_c = r"^38(1|2|5|9)"

phoheMatch = re.match(pattern_c, phoneNumber)

phone_map = {
    "381": "Serbia",
    "382": "Montenegro",
    "385": "Croatia",
    "389": "Bosnia and Herzegovina"
}

if phoheMatch:
    prefix = "38"+phoheMatch.group(1)
    print(f"The prefix is {prefix} and the country is {phone_map[prefix]}")