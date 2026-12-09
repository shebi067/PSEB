
# Ex: Smallest and largest

def min_max(numbers):
    if not numbers:
        return None, None

    smallest = numbers[0]
    largest = numbers[0]

    for num in numbers[1:]:
        if num < smallest:
            smallest = num
        if num > largest:
            largest = num

    return smallest, largest



low, high = min_max([45, 12, 89, 33])
print(f"low = {low}, high = {high}")