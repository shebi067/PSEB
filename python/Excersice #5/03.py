# Exercise 3: Student report
# Make a class Student with a name and a list of marks . Add average() , grade() (A: 80+,
# B: 70+, C: 60+, else F) and report() . grade() must use average() , and report() must
# use both.


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def grade(self):
        avg = self.average()
        if avg >= 80:
            return "A"
        elif avg >=70:
            return "B"
        elif avg >=60:
            return "C"
        else:
            return "F"

    def report(self):
        avg = self.average()
        grd = self.grade()
        print(f"Student: {self.name}  Average: {avg:.2f} Grade: {grd}")


stud1 = Student("Ali", [89,76,88,76])
stud2 = Student("Meerub", [87,45,78,99])


stud1.report()
stud2.report()