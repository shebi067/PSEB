
# Q5. Class report from tuples. Each record is a tuple (name, marks). Write
# class_report(records) that returns a tuple of (average rounded to 2, topper’s name, list of
# names below 60).
# records = [("Ali", 85), ("Sara", 92), ("Ahmed", 58)]
# Test: class_report(records) → (78.33, 'Sara', ['Ahmed'])




def class_report(records):
    
    total_marks = 0
    topper = ""
    highest = int()
    below = []


    for name, mark in records:
        total_marks += mark
        if mark > highest:
            highest = mark
            topper = name
        if mark < 60:
         below.append(name)       
    average = round(total_marks/len(records), 2)
    return(average, topper, below)


records = [("Ali", 85), ("Sara", 92), ("Ahmed", 58)]
print(class_report(records))
