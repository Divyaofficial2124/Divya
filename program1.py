class Calculator:
    def __init__(self, a, b, operation):
        self.a = a
        self.b = b
        self.operation = operation.lower()
    def calc(self):
        if self.operation in ['add', '+']:
            return self.a + self.b
        elif self.operation in ['sub', '-']:
            return self.a - self.b
        elif self.operation in ['mul', '*']:
            return self.a * self.b
        elif self.operation in ['div', '/']:
            return self.a / self.b if self.b != 0 else "Error: Division by zero"
        else:
            return "Error: Invalid operation"

try:
    a = float(input("Enter value for a: "))
    b = float(input("Enter value for b: "))
    operation = input("Enter operation (add, sub, mul, div or +, -, *, /): ")
    c = Calculator(a, b, operation)
    print("Result:", c.calc())
except ValueError:
    print("Error: Please enter valid numbers.")
