import random

alphabet = "abcdefghijklmnopqrstuvwxyz"
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digits = "0123456789"
signs = "!@#$%^&*()"


def generate_password(lowercase, numbers, uppercase, sign):
    password = []
    for i in range(4):
        
        if lowercase == True:
            for i in range(5):
                letter = random.choice(alphabet)
                password.append(letter)

        if uppercase == True:
            for i in range(5):
                letter = random.choice(ALPHABET)
                password.append(letter)

        if numbers == True:
            for i in range(5):
                numeral = random.choice(digits)
                password.append(numeral)

        if sign == True:
            for i in range(5):
                a = random.choice(signs)
                password.append(a)

        random.shuffle(password)

        return ''.join(password)





