# elif,and others (and,or,not etc.)


Ali = 25
licence = True
Helmet = True
Drunk = False

if Ali>= 19 and licence and Helmet and not Drunk :
    print("You can ride")

elif Ali >=19 and not licence:
    print("Age is corect, but does not have licence")

else:
    print("You can't Ride")

# Nested If else

account_active = True
role2 = "Admin"

if account_active:
    print("Account is active")
    if role2 == "Admin":
        print("Welcome to admin panel")
    else:
        print("Welcome to seller panel")
else:
    print("Your account is not activated")


account_active1 = True
role = input("Enter Your role : ")

if account_active1:
    if role == "Admin":
        print("Welcome to Admin Panel")
    elif role == "Seller":
        print("Welcome to seller Panel")
    elif role == "Buyer":
        print("Welcome to Buyer Page")
else:
    print("Please activate your account first")


# Ternary Operator 
marks = 90
status = "Pass" if marks>=50 else "Fail"
print(status)

# Task 1 Atm withdrawal

balance = 50000
pin = 1234
pin1 = int(input("Enter your Pin: "))

if pin1 == pin:
    print("Account Login")


    amount = int(input("ENter the withdraw amount: "))
    if amount<= balance and amount >0:
        balance = balance - amount
        print("Withdrawl successful! Remaining Balance:", balance)
    elif amount > balance:
        print("Insufficent Balance")
    else:
        print("Incorrect Amount Entered")
else:
    print("Incorrect")



# Task 2  e-commerce discount

bill = int(input("Enter total amount of bill: "))

is_vip = input("Are you A Vip Member?: ").strip().lower()

if bill >= 5000 and is_vip == "yes":
    bill = bill * 0.80
    print("20% VIP Mega Discount! Final Bill", bill)
elif bill>= 5000:
    bill = bill * 0.90
    print("10% Regular Discount!", bill)
elif is_vip == "yes" and bill <= 5000:
    bill = bill*0.95
    print("5% Vip Discount", bill)

else:
    print("Final bill:", bill)





