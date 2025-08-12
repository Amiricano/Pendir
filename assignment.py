num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if num1 > num2:
    print(f"{num1} is bigger.")
elif num2 > num1:
    print(f"{num2} is bigger.")
else:
    print("Both numbers are equal.")

n1 = float(input("\nEnter first number: "))
n2 = float(input("Enter second number: "))
n3 = float(input("Enter third number: "))

average = (n1 + n2 + n3) / 3
print(f"The average is {average}")

num = float(input("\nEnter a number: "))

if num < 0:
    print("Negative")
elif num == 0:
    print("Zero")
else:
    print("Positive")

month = int(input("\nEnter month number (1-12): "))

if month in [1, 2, 12]:
    print("Winter")
elif month in [3, 4, 5]:
    print("Spring")
elif month in [6, 7, 8]:
    print("Summer")
elif month in [9, 10, 11]:
    print("Autumn")
else:
    print("Invalid month number.")

age = int(input("\nEnter your age: "))

if age >= 18:
    license_status = input("Do you have a driver’s license? (yes/no): ").strip().lower()
    if license_status == "yes":
        print("Can you drive")
    else:
        print("Requires a license")
else:
    print("Not old enough")
