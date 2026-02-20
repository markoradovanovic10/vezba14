import re

name = "Tomislav Nikolic"

pathern = r"^[A-Za-z]+ [A-Za-z]+"

if re.search(pathern, name):
    print("The string is a name.")