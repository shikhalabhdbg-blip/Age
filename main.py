
age = int(input("Enter the age: "))
if age >= 10:
    if age <= 20:
        print("Yes, the age is between 10 and 20.")
    else:
        print("No, the age is not between 10 and 20 (it is too high).")
else:
    print("No, the age is not between 10 and 20 (it is too low).")