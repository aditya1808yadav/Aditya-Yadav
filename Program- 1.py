class Calculator:
    def __init__(self):
        self.a = 0.0
        self.b = 0.0
        self.operation = ""

    def get_input(self):
        self.a = float(input("Enter first number: "))
        self.b = float(input("Enter second number: "))
        self.operation = input("Enter operation (add, sub, mul, div): ")

    def calculate(self):
        if self.operation.lower() == "add":
            print("Result:", self.a + self.b)
        elif self.operation.lower() == "sub":
            print("Result:", self.a - self.b)
        elif self.operation.lower() == "mul":
            print("Result:", self.a * self.b)
        elif self.operation.lower() == "div":
            if self.b != 0:
                print("Result:", self.a / self.b)
            else:
                print("Error: Cannot divide by zero")
        else:
            print("Invalid operation type!")

# Run the calculator
calc = Calculator()
calc.get_input()
calc.calculate()
