#Calculator Class with Exception Handling
class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            print("Error: cannot divide by zero")
            return None

calc = Calculator()#object

try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    print("Add:", calc.add(a, b))
    print("Subtract:", calc.subtract(a, b))
    print("Multiply:", calc.multiply(a, b))

    result = calc.divide(a, b)
    if result is not None:
        print("Divide:", result)
except ValueError:
    print("Please enter numbers only")