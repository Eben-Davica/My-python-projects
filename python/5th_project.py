import random
import sys

# Function to generate a 6-digit code
def generate_code():
    return str(random.randint(100000, 999999))

# Credentials
users = {
    "tom": "admin123",   # Admin
    "jerry": "user123"   # Regular User
}

# Login system
username = input("Enter username: ")
password = input("Enter password: ")

if username in users and password == users[username]:
    if username == "tom":  # Admin section
        print("\n✅ Welcome Admin Tom")
        try:
            num = int(input("How many codes do you want to generate? "))
            codes = set()
            while len(codes) < num:
                codes.add(generate_code())

            print(f"\n📲 {num} unique verification codes:")
            for i, code in enumerate(codes, start=1):
                print(f"Code {i}: {code}")
        except ValueError:
            print("❌ Please enter a valid number.")
   else:  # User section
        print("\n👋 Welcome Jerry (User)")
        print("You don’t have permission to generate codes.")
else:
    print("\n❌ Invalid username or password. Exiting...")
    sys.exit()