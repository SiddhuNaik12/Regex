import re
text="katatk bat mat rat pyatat"
result=re.findall(".at",text)
print(result)

text="Python is easy"
print(bool(re.search("^Python",text)))
print(bool(re.search("^easy",text)))
print(bool(re.search("Python$",text)))
print(bool(re.search("easy$",text)))