import re

f = open("info.txt", "w")
f.write("name: mitesh email: mitesh110@gmail.com phone: 9876543210")
f.close()

f = open("info.txt", "r")
data = f.read()
f.close()

emails = re.findall(r"[\w.-]+@[\w.-]+", data)
phones = re.findall(r"\d{10}", data)

print("extracted email:", emails)
print("extracted phone:", phones)
