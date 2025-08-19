try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(a / b)
except ZeroDivisionError:
    print("Not defined - Cannot divide by zero.")
except ValueError:
    print("pagla ugla hai kya re")
except SyntaxError:
    print("Syntax error in the code.")
