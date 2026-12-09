
# Ex: Primes

import math


def is_prime(n):
    if n < 2:
        return False

    limit = math.isqrt(n)
    for divisor in range(2, limit + 1):
        if n % divisor == 0:
            return False

    return True


def primes_up_to(n):
    primes = []
    for num in range(2, n + 1):
        if is_prime(num):
            primes.append(num)
    return primes


# Test
print(is_prime(1))
print(is_prime(29))
print(primes_up_to(20))