import re
text="cat rat bat mat"
result=re.findall("[cb]at",text)
print(result)

result=re.findall("[a-m]at",text)
print(result)

text="Order numbers: 123 45 678 9"
result=re.findall("[0-9]+",text)
print(result)

result=re.findall("[^0-9]",text)
print(result)