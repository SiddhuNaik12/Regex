import re
# split
#\s+ = one or more spaces
text="pyhton is very easy"
result=re.split(r"\s+",text)
print(result)
# Split by comma or space
text="apple, banana orange,grapes"
result=re.split(r"[,\s]+",text)
print(result)
# Split by digits
text="item1item2item3"
result=re.split(r"\d+",text)
print(result)

# sub() replace using patterns
text="abc123xyz456"
# remove digits
result=re.sub(r"\d+","",text)
print(result)
# Replace spaces with dash
text ="python is very easy"
result=re.sub(r"\s+","-",text)
print(result)
# Mask phone number
text="my numver is 9876543210"
result=re.sub(r"\d{6}","XXXXXX",text)
print(result)
