# Q8: password

while True:
    password = input("Enter a password: ")

    has_length = len(password) >= 8
    has_digit = False
    has_upper = False

    for char in password:
        if char.isdigit():
            has_digit = True
        if char.isupper():
            has_upper = True

    if has_length and has_digit and has_upper:
        print("Password accepted")
        break
    else:
        print("weak")