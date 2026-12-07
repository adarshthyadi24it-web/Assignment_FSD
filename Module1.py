
print("================================")
print("       WELCOME TO MY APP")
print("================================")

name = input("Enter your name: ")
age = input("Enter your age: ")
course = input("Enter your course: ")
college = input("Enter your college: ")
hobby = input("Enter your hobby: ")

print("\n========== INTRO CARD ==========")
print("Name     :", name)
print("Age      :", age)
print("Course   :", course)
print("College  :", college)
print("Hobby    :", hobby)
print("================================")

print("\n1. Unit Converter")
print("2. Currency Converter")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("\n1. Kilometer to Meter")
    print("2. Meter to Kilometer")
    print("3. Celsius to Fahrenheit")
    print("4. Kilogram to Gram")

    unit = int(input("Select conversion: "))
    value = float(input("Enter value: "))

    if unit == 1:
        print("Result:", value * 1000, "meters")
    elif unit == 2:
        print("Result:", value / 1000, "kilometers")
    elif unit == 3:
        print("Result:", (value * 9/5) + 32, "Fahrenheit")
    elif unit == 4:
        print("Result:", value * 1000, "grams")
    else:
        print("Invalid conversion choice")

elif choice == 2:
    print("\n1. INR to USD")
    print("2. USD to INR")

    currency = int(input("Select conversion: "))
    amount = float(input("Enter amount: "))

    if currency == 1:
        print("Result:", amount / 90, "USD")
    elif currency == 2:
        print("Result:", amount * 90, "INR")
    else:
        print("Invalid currency choice")

else:
    print("Invalid choice")

print("\nThank you for using the app!")
