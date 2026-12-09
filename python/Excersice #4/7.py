
# Ex: Average of any number of marks

def average(*marks):
    if not marks:
        return 0

    return sum(marks) / len(marks)


print(average(80, 90, 70))
print(average(55, 65))
print(average())