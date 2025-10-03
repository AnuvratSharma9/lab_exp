# Write a program to create a Simple Calculator using a switch case
num1 = float(input("Enter First Number: "))
num2 = float(input("Enter Second Number: "))
print("Choose Operator: +, -, *, /, %, **")
op = input("Enter Operator: ")
match op:
    case '+':
        print("Sum",num1+num2)
    case '-':
        print("Subtract",num1-num2)
    case '*':
        print("Multiply",num1*num2)
    case '/':
        print("Division",num1/num2)
    case '%':
        print("Remainder",num1%num2)
    case '**':
        print("Power",num1**num2)
    case _:
        print("Invalid Operator")