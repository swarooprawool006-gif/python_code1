class calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b

    def add(self):
        return self.a + self.b

    def sub(self):
        return self.a - self.b

    def mul(self):
        return self.a * self.b

    def div(self):
        return self.a / self.b

a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
choice = input("Enter your choice (add/sub/mul/div):")
calc = calculator(a,b)
if choice == "add":
    print("Addition of two numbers is:",calc.add())
elif choice == "sub":
    print("Subtraction of two numbers is:",calc.sub())
elif choice == "mul":
    print("Multiplication of two numbers is:",calc.mul())
elif choice == "div":
    print("Division of two numbers is:",calc.div())