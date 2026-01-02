import re
text="Python is easy. Python is powerful."
result=re.findall("Python",text)
print(result)
text="python is easy"
result=re.findall("java",text)
print(result)
text="python Python PYTHON"
result=re.findall("python",text,re.IGNORECASE)
print(result)
