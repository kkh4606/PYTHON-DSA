# def create_phone_number(n):

#     return f"({''.join(str(i) for i in n[0:3])}) {''.join(str(i) for i in (n[3:6]))}-{''.join( str(i) for i in  (n[6:]))}"


def create_phone_number(n):
    return "({}{}{}) {}{}{}-{}{}{}{}".format(*n)


print(create_phone_number([1, 2, 3, 4, 5, 6, 7, 8, 9, 0]))
