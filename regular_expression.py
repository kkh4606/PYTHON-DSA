import re


pattern = re.compile(f'^[a-zA-Z0-9].png$')

if pattern.match('1.pn'):
    print('match')