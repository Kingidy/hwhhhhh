import random
import string

def generate_password(length=10):
    characters = string.ascii_letters + string.digits
    password = random.sample(characters, length)
    return ''.join(password)

print("Generated Password:", generate_password())