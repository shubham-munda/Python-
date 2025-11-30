class Calculator:
    def add(self, a, b):
        return a + b

    @staticmethod
    def multiply(a, b):
        return a * b

calc = Calculator()

print(calc.add(2, 3))         # 5
print(Calculator.multiply(2, 3))  # 6
