# Write a python program that accepts the length of three sides of a triangle as inputs. The program should
# indicate whether or not the triangle is aright-angled triangle.  Also find out its
# area using herons formula 
s1=int(input("Enter first side:"))
s2=int(input("Enter Second side:"))
s3=int(input("Enter Third side:"))

base,hei,hyp = sorted([s1,s2,s3])
if hyp**2 == base**2 + hei**2:
    print("It is a right angled triangle")
    print("Area of triangle : ",0.5*base*hei)
else:
    print("It is not a Right angled triangle")
    s = (s1+s2+s3)/2
    print("Area using Heron's formula: ",(s*(s-s1)*(s-s2)*(s-s3))**0.5)