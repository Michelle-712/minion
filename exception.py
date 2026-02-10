try:
    age = int(input("Enter your age: "))
    print(20/age)
except ZeroDivisionError:
    print("You cannot divide by zero")
except ValueError:
    print("Invalid input")
finally:
    print("Goodbye")
