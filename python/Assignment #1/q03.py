

# Q3. Character counter. Write count_types(text) that loops over the text and returns a
# tuple of (letters, digits, spaces, others).
# Test: count_types("Pakistan 2026!") → (8, 4, 1, 1)


def count_type(text):
    letters = 0
    digits =0 
    spaces = 0
    others = 0
    
    for count in text:
        if count.isalpha():
            letters+=1  
        elif count == " ":
            spaces +=1
        elif count.isdigit():
            digits+=1
        else:
            others +=1

    return (letters,digits,spaces,others)

print(count_type("Pakistan 2026!"))
