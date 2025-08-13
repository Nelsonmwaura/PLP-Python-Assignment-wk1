print("Calculator")
print("---------")

a = input("First number: ")
b = input("Second number: ")
op = input("Operation (+,-,*,/): ")

a = float(a)
b = float(b)

if op == "+":
    print(f"{a} + {b} = {a + b}")
elif op == "-":
    print(f"{a} - {b} = {a - b}")
elif op == "*":
    print(f"{a} * {b} = {a * b}")
elif op == "/":
    print(f"{a} / {b} = {a / b}")
else:
    print("Invalid operation") 