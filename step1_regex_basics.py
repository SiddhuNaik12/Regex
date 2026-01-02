import re
text="Python is easy"
result=re.search("Python",text)
print(result)
result=re.search("java",text)
print(result)
if(re.search("Python",text)):
    print("pattern found")
else:
    print("pattern not found")