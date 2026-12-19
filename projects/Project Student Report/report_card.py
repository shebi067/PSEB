
SUBJECTS = ("English", "Maths", "Computer")



def get_marks(subject):
    while True:
        user_input = input(f"{subject} Marks: ") 
        try:  
            marks = float(user_input) # using float because of decimal roundoff instead of int
            if marks.is_integer():
                marks = int(marks)
                
            if 0 <= marks <= 100: # cheks the mark between 0 and 100
                return marks
        except ValueError:
            pass
        
        print("Invalid Marks, try again")

def calculate_result(marks):
    """Calculate total percentage and grade card."""  # docstrings in function that maintain the structure if output
    total = sum(marks)
    percentage = round((total / (len(marks) * 100)) * 100, 2) 

    if percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"
    return (total, percentage, grade)

def print_report(name, marks):
    """Print an individual student's report card."""
    total, percentage, grade = calculate_result(marks)
    status = "Pass" if grade != "F" else "Fail"
    
    print("\n------ Report Card ------")
    print(f"Name: {name}")
    for subject, score in zip(SUBJECTS, marks): # zip joins two or more sequence like tuple, lists and strings
        print(f"{subject:<10} {score}")
    print(f"Total: {total}    Percentage: {percentage}%")
    print(f"Grade: {grade}    Result: {status}")
    print()


def find_topper(students):
    """Return (topper_name, topper_percentage) from a list of (name, marks) tuples."""
    topper_name = ""
    topper_percentage = -1.0

    for name, marks in students:
        _,percentage,_= calculate_result(marks)
        if percentage > topper_percentage:
            topper_percentage=percentage    
            topper_name = name
        
    return (topper_name, topper_percentage)


def main(): # this is the main programm that use all functions 
    while True:
        try:
            students_number = int(input("How many Students? "))
            print()
            if students_number > 0:
                break 
        except ValueError:
            pass
        print("Invalid number of Students!")
    students  = []
    for i in range(1, students_number +1) :
        name = input(f"Students {i} name: ").strip().title()
        marks = tuple(get_marks(subject) for subject in SUBJECTS) 
        students.append((name, marks))
        print()

    for name, marks in students:
        print_report(name, marks)


    topper_name, topper_percentage = find_topper(students)
    percentage = [calculate_result(marks)[1] for _, marks in students]
    class_average = round(sum(percentage)/ len(percentage), 2)

    print()
    print(f"Topper: {topper_name} ({topper_percentage}%)")
    print(f"Class Average: {class_average}%")

   

if __name__ == "__main__":
    main()




