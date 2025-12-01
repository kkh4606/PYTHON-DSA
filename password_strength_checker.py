import  re
import  string

password_pattern = re.compile(r"[a-zA-Z0-9][!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~]")

symbols = string.punctuation
print(symbols)

password = input('password ?')

if len(password) < 8:
    print('Password must be at least 8 character long')
    
elif password_pattern.match(password):
    print('Match')
    
else:
    print('no match')
    