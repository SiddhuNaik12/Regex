import re
text="I love Python"
result=re.match("Python",text)
print(result)

print(re.match("I",text))

##search()
result=re.search("Python",text)
print(result)