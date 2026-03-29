# simple calculator project

a=int(input("Enter first number: "))
b=int(input("Enter second number: "))

print("choose operation: +  -  *  /")
op=input("Enter operater: ")
 
if op == "+":
    print("Result:", a + b)
elif op == "-":
    print("Result:", a - b)
elif op == "*":
    print("Result:", a * b)
elif op == "/":
    if b != 0:
         print("Result:", a/b)
    else:
        print("Cannot divide by zero")
else:
    print("invalid operator")
