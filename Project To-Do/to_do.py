
# title=[
#     {"title": "Buy groceries", "done": False}
#     {"title": "Call Ali", "done": False}
#     {"title": "Finish Python assignment", "done": True}

# ]




tasks = []


#  def (define)  make this variable useable in whole code 
# Number from 1
# People count from 1, even though the index starts at 0
# [x] or [ ]
# Nothing to show?
# Print No tasks yet

def show():
    if len(tasks) == 0:
        print("No tasks added")
    else:
        for i in range(len(tasks)):
            status = "[x]" if tasks[i]["done"] else "[]"
            print(f'{i + 1}. {status} {tasks[i]["title"]}')


while True:
    print("\n ____My TO DO List____")
    print("1. Add task")
    print("2. View Task")
    print("3. Mark Done")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Choose an option: ")
# adding a task (Create)
# Ask for the title
# Use input()
# Empty? Refuse it
# Show a message, don’t add it
# Save it
# A new dictionary with "done": False goes at the end of tasks

    if choice == "1":
        title = input("Task: ")
        if title == "":
            print("Task cannot be empty")
        else:
            tasks.append({
                "title": title,
                "done": False
            })
            print("Task Successfully Added")
# viewing all tasks
    elif choice == "2":
        show()
# marking task as dine
# Show the list first
# So the user can see the numbers
# Check the number
# Between 1 and the number of tasks, else Invalid
# Change it
# Set that task’s "done" to True

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks yet")
        else:
            show()
            try:
                number = int(input("Task number: "))
                if 1 <= number <= len(tasks):
                    index = number - 1
                    tasks[index]["done"] = True
                    print(f'Marked as done: {tasks[index]["title"]}')
                else:
                    print("Invalid Number")
            except ValueError:
                print("Please enter a number")
# delteing the tasks
# Same number check
# Exactly like option 3
# Remove it
# Take the task out of the list and print its title
# Numbers shift
# After a delete, the next view starts from 1 again

    elif choice == "4":
        if len(tasks) ==0:
            print("no tasks yet")
        else:
            show
            try:
                number = int(input("Number: "))
                if 1<= number <= len(tasks):
                    index = number - 1
                    removed = tasks.pop(index)
                    print(f"Deleted : {removed["title"]}")
                else:
                    print("invalid number")
            except ValueError:
                print("Invalid Number")
# exit
# Count done and pending
# Loop through tasks and count each kind
# Print the summary
# Then say goodbye (i will say allah hafiz)
# break
# Leave the while loop: the program ends

    elif choice =="5":
        done = 0
        pending= 0
        for task in tasks:
            if task ["done"]:
                done +=1
            else:
                pending+=1
        print(f"Done: {done} Pending Tasks: {pending}")
        print("Allah Hafiz")
        break

    else:
        print("Invalid choice: please entet from 1 to 5")

    