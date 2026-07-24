import math

# scientific calculator with loop
while True:
    print("\n=== Scientific Calculator ===")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Square Root")
    print("6. Power (x^y)")
    print("7. Trigonometry (sin, cos, tan)")
    print("8. Exit")

    operation = int(input("Enter choice (1-8): "))

    if operation == 8:
        print("Exiting... Thank you!")
        break

    # For operations that need two numbers
    if operation in [1, 2, 3, 4, 6]:
        a = float(input("Enter your first number: "))
        b = float(input("Enter your second number: "))

    # For operations that need one number
    elif operation in [5, 7]:
        a = float(input("Enter the number (or angle in degrees): "))

    # Perform calculations
    if operation == 1:
        print("Result:", a + b)
    elif operation == 2:
        print("Result:", a - b)
    elif operation == 3:
        print("Result:", a * b)
    elif operation == 4:
        if b == 0:
            print("Error! Division by zero is not allowed.")
        else:
            print("Result:", a / b)
    elif operation == 5:
        print("Result: √", a, "=", math.sqrt(a))
    elif operation == 6:
        print("Result:", a, "^", b, "=", math.pow(a, b))
    elif operation == 7:
        radians = math.radians(a)
        print("sin(", a, "°) =", math.sin(radians))
        print("cos(", a, "°) =", math.cos(radians))
        print("tan(", a, "°) =", math.tan(radians))
    else:
        print("Invalid choice, please try again.")
