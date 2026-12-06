

#  Name formatter. Write format_name(name) that removes extra spaces, capitalises
# every word and returns a tuple of (full name, initials).
# Test: format_name(" muhammad ali khan ") → ('Muhammad Ali Khan', 'M.A.K.')


def format_name(name):
    words = name.strip().split()
    names = " ".join(word.capitalize()for word in words)
    initials = " ".join(word[0].upper()for word in words) + " "

    return (names,initials) 



print(format_name(" muhammad ali khan "))


