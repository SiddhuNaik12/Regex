import re
text="color colour colouur"
result=re.findall("colou*r",text)
print(result)
text="100 20 5"
result=re.findall("[0-9]+",text)
print(result)
text="color colour"
result=re.findall("colou?r",text)
print(result)
text="111 11 1"
result=re.findall("1{2}",text)
print(result)
text="1111 111 11 1"
result=re.findall("1{1,5}",text)
print(result)