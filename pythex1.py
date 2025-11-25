def multiply(a, b):
    print("Multiplication res:", a * b)

def modulus(a, b):
    print("Modulus res:", a % b)

while True:
    print('''
1. Multiplication
2. Modulus''')

    choice = int(input("Enter your choice: "))

    if choice == 0:
        print("Exiting program.")
        break

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if choice == 1:
        multiply(a, b)
    elif choice == 2:
        modulus(a, b)
    else:
        print("Invalid choice!")
