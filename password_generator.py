import  string
import  random
import  secrets



alphabet = string.ascii_letters
numbers = string.digits
symbols = string.punctuation


length = 14

password = [
    secrets.choice(alphabet),
    secrets.choice(numbers),
    secrets.choice(symbols)
    ]
mixed = alphabet + numbers + symbols

for _ in range(length - 3):
    password.append(secrets.choice(mixed))
    
secrets.SystemRandom().shuffle(password)

print("".join(password))

