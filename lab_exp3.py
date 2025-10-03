# Consider the string to Python Perform the following operations:
# Count the number of alphabets in the given string.
# To extract characters in the given, range from the given string.
# Check if the string is alphanumeric or not.
str='Welcome to Python programming'
count = 0
for i in str:
    if i.isalpha():
        count += 1
print("The number of alphabets in the string is: ",count)

start=int(input("Enter starting index: "))
end=int(input("Enter ending index: "))
# step=int(input("Enter step value: "))
# for i in range(start,end,step):
#     print(str[i],end= " ")
# print()
print("The Extracted substring is:",str[start:end])

print("The given string is alphanumeric : ",str.isalnum())