import re

text = "my rollno is 110 and course is mca"

pattern = r"\d+"
result = re.findall(pattern, text)
print("digits found:", result)

if re.search("mca", text):
    print("pattern matched")
else:
    print("pattern not matched")
