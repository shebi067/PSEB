
# Q9. Mobile number check. Write is_valid_mobile(number) that returns True only if the
# number is 12 characters, starts with 03, has a dash at index 4, and every other character is
# a digit.

# Test: "0300-1234567" → True · "0300 1234567" → False · "1300-1234567" → False · "0300-
# 12345" → False


def is_valid_mobile(number):
    if len(number) ==12:
        return False
        if not number.startswith("03"):
            return False
            if number[4] != "-":
                return False
                
                return number[:4].isdigit and number[5:].isdigit




print(is_valid_mobile("0300-1234567"))  
print(is_valid_mobile("0300 1234567"))  
print(is_valid_mobile("1300-1234567")) 
print(is_valid_mobile("0300-12345"))   

