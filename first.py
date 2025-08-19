def calc_operations(first, second):
    if operator == '+':
        print(first + second)
    elif operator == '-':
        print(first - second)
    elif operator == '*':
        print(first * second)
    elif operator == '/' and second != 0:
        print(first / second)
    elif operator == '//' and second != 0:
        print(first // second)
    elif operator == '/' or '//' and second == 0:
        print("not-defined")     
    elif operator == '%':
        print(first % second)
    elif operator == '**':
        print(first ** second)
    else:
        print("invalid operation")

int1 = int(input("Enter first number: ")) 
operator = input("Operator:")
int2 = int(input("Enter second number: ")) 

calc_operations(int1, int2)                                  