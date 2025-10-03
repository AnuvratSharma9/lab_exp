# Write a python program to convert temperature to and from Celsius to Fahrenheit.
print("Choose: \n1. Celsius to Fahrenheit \n2. Fahrenheit to Celsius")
choice=int(input("Enter your choice: "))
if choice==1:
    celsius=float(input("Enter temperature in Celsius: "))
    fah = (celsius * 9/5) + 32
    print(f"Temperature in Fahrenheit: {fah}")
elif choice==2:
    fahrenheit=float(input("Enter temperature in Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    print(f"Temperature in Celsius: {celsius}")
else:
    print("Invalid choice")