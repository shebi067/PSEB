

# Ex: Palindrome checker

def is_palindrome(word):
    cleaned = word.lower()
    return cleaned == cleaned[::-1]



print(is_palindrome("Madam"))
print(is_palindrome("level"))
print(is_palindrome("python"))