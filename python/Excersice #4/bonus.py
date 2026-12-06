
def is_even(n):
    if n%2 ==0:
        return "even"
    else:
        return "odd"



num = int(input("Type a number:" ))
result = is_even(num)
print(f"{num} is {result} number.")


def max_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print(max_of_three(10,45,29))


def average(*marks):
    if len(marks) == 0:
        return 0
    return sum(marks) / len(marks)


print(average(80, 90, 70)) 
print(average(85, 95)) 



def make_profile(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

make_profile(name="Sara", age=22, city="Lahore")

