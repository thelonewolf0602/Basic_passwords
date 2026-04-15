import string
import secrets
import random

def password_generator(upper_no=2, lower_no=2, digits_no=2, symbols_no=2):
    password = ''

    string_lower = string.ascii_lowercase
    string_upper = string.ascii_uppercase
    string_digits = string.digits
    string_symbols = string.punctuation

    sequence1 = [string_upper, string_lower, string_digits, string_symbols]
    sequence2 = [upper_no, lower_no, digits_no, symbols_no]

    for chars, count in zip(sequence1, sequence2):
        for _ in range(count):
            password += secrets.choice(chars)

    # Shuffle password
    shuffled = ''.join(random.sample(password, len(password)))
    return shuffled


# ---- User Input Section ----
upper_no = int(input('Enter number of uppercase letters (default 2): ') or 2)
lower_no = int(input('Enter number of lowercase letters (default 2): ') or 2)
digits_no = int(input('Enter number of digits (default 2): ') or 2)
symbols_no = int(input('Enter number of symbols (default 2): ') or 2)

final_password = password_generator(upper_no, lower_no, digits_no, symbols_no)
print("Generated Password:", final_password)