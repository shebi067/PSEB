# while loop

counting = 1

while counting <=10:
    print("Countingg", counting)
    counting = counting + 1

while True:
    command = input("Kuch likhna hoga yaha: ").lower()
    # exit is just a randow word for stopping loop
    if command == "exit":
        print("Program is stopping...")

    print("You type:", command)