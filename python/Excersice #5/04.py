# Exercise 4: Count the objects
# Make a class Student that counts how many students have been created. Every time a
# new object is made, the count goes up by 1. Make 3 students and print the count


class Students:
    count = 0
    
    def __init__(self, name ):
        self.name = name
        Students.count += 1

s1 = Students("Mehwish")
s2 = Students("Alishbah")
s3 = Students("Maaz")

print(Students.count)