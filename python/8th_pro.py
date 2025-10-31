import sys
import random


def generate_code():
    return str(random.randint(100000, 999999))

username = input("Enter username")
password = input("Enter Password")

if username == "tom" and password == "1234":
    print(" Your 6-digit code are:")
for i in range(3):
    print(f"code {i+1}: {generate_code()}")
else:
    print("incorrect password")
