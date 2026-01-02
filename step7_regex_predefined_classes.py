import re
text="My number is 98765"
#/d=\d  = any single digit from 0 to 9
print(re.findall(r"\d",text))
print(re.findall(r"\d+",text))
text="abc123"
#\D = anything except digits
print(re.findall(r"\D",text))
print(re.findall(r"\D+",text))
text="user_name123"
#\w = letters (a–z, A–Z) + digits (0–9) + underscore (_)
print(re.findall(r"\w",text))
print(re.findall(r"\w+",text))
text="user@name#123"
#\W=symbols,spaces,special characters
print(re.findall(r"\W",text))
#\s=space,tab, new line
text="python is easy"
print(re.findall(r"\s",text))
#\S = letters, numbers, symbols (everything except space)
print(re.findall(r"\S",text))