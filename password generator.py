import random
import string

# Define characters
letters = string.ascii_letters   # a-z, A-Z
digits = string.digits           # 0-9
symbols = "!@#$%&*()_+-={}[]:;,.<>?/"

# Combine all characters
all_characters = letters + digits + symbols

# Ask user for password length
length = int(input("Enter password length: "))

# Generate password
password = ""
for i in range(length):
    password += random.choice(all_characters)

print("Generated Password:", password)
