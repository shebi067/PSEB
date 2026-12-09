
# Ex: Countdown

def countdown(n):
    for current in range(n, 0, -1):
        yield current



for value in countdown(5):
    print(value)
print("Go!")