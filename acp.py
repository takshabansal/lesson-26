import random
def generate_password(length=12, count=1):
    lower = "abcdefghijklmnopqrstuvwxyz"
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    digits = "0123456789"
    special = "!@#$%^&*()-_=+[]{};:,.?/"
    all_chars = lower + upper + digits + special
    passwords = []
    for _ in range(count):
        password_list = [
            random.choice(lower),
            random.choice(upper),
            random.choice(digits),
            random.choice(special)
        ]
        password_list += random.choices(all_chars, k=length - 4)
        random.shuffle(password_list)
        passwords.append("".join(password_list))
    return passwords
length = int(input("Enter password length: "))
count = int(input("How many passwords to generate? "))
for i, pwd in enumerate(generate_password(length, count), start=1):
    print(f"Password {i}: {pwd}")