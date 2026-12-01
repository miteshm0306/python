import re

text = "python programming 101 and python 202"

m = re.match("python", text)
print("match:", m.group())

s = re.search("programming", text)
print("search:", s.group())

f = re.findall(r"\d+", text)
print("findall:", f)

sub_text = re.sub("python", "java", text)
print("after sub:", sub_text)
