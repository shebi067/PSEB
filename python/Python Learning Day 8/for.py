# Ex 1: 1 se 30 tak sirf Even numbers print karna aur unhein count karna:
even_count=0

for i in range(1, 30):
    if i % 2 == 0:
        print(i)
        even_count = even_count + 1

print(even_count)


# Ex 2: Multiplication Table


user = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{user} x {i} = {user*i}")



# Ex 3 : Even/Odd Counter & Sum

even = 0
odd = 0
sum = 0

for i in range(1, 51):
    if i%2 == 0:
        sum += 1
        
    else:
        
        even = even + 1
        odd = even +1

print(even)
print(odd)
print(sum)


# Ex 4 : Usage of continue and breaks 

for i in range(1, 21):
    if i%3 == 0:
        continue
    if i == 17:
        break
    print(i)


# Ex 5 Vowel & Consonant Counter (String par for loop)

user = input("Enter a sentance: ")

vowel_count = 0
constant = 0

for i in user:
    if i.isalpha():
        if i.lower() in "aeiou":
            vowel_count += 1 
        else:
            constant +=1

print(vowel_count)
print(constant)


