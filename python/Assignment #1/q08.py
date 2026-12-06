


# Q8. Number triangle. Write print_triangle(n) that prints this pattern with nested loops
# (this one prints instead of returning).
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# Test: print_triangle(4) → the pattern above

def print_trinagle(n):
    

    for row in range(1, n+1):
        for col in range (1, row +1):
            print(col, end=" ")
        print()

print_trinagle(4)




# def print_triangle(n):
#   for row in range(1, n + 1):
#     for col in range(1, row + 1):
#       print(col, end=" ")
#     print()


# # Test
# print_triangle(4)