import re
# email validation
email="user123@GMAIL.COM"
pattern=r"^[a-zA-Z0-9._]+@[a-zA-Z]+\.[a-zA-Z]{2,}$"
if re.match(pattern,email):
    print("valid mail")
else:
    print("imvalid mail")

#phone number validation
phone="9846734623"
pattern=r"^[6-9]\d{9}$"
if re.match(pattern,phone):
    print("valid phone number")
else:
    print("invalid phone number")

#password validation
password="Python@123"
pattern=r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$"
if re.match(pattern,password):
    print("Stromg passwprd")
else:
    print("weak passwoprd")