# Q10. Number analyzer (functions calling functions). Write small helpers is_even(n),
# is_prime(n) and digit_sum(n), then analyze(n) that uses them and returns a tuple of (is
# even, is prime, number of digits, digit sum, is palindrome).
# Test: analyze(121) → (False, False, 3, 4, True) · analyze(13) → (False, True, 2, 4, False)




def is_even(n: int) -> bool:
    return n % 2==0
    

def is_prime (n: int) -> bool:
    if n> 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n%i == 0:
            return False
    return True

def digit_sum(n: int) -> int:
    total = 0
    for ch in str(abs(n)):
        total+=int(ch)
    return total

def analyze(n : int)-> tuple:
    even_flag = is_even(n)
    prime_flag = is_prime(n)
    digits_str = str(abs(n))
    num_digits = len(digits_str)
    total_digits = digit_sum(n)
    palindrome_flag = digits_str == digits_str[::-1]
    return(even_flag,prime_flag,num_digits,total_digits,palindrome_flag)



if __name__ == "__main__":
   print(analyze(121))  
   print(analyze(13))
   print(analyze(54))

