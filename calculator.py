print("------------Calculator---------")
import math
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
c=input("Enter operation :\n 1.Addition\n 2.Subtraction \n 3.Multiply \n 4.Divide \n 5.Remainder\n 6.square root of " \
"first no. \n 7.log of first no.\n")
if c=="1":
    print("Addition: ",a+b)
elif c=="2":
    print("Subtraction: ",a-b)
elif c=="3":
    print("Multiply: ",a*b)
elif c=="4":
    if b!=0:
        print("Divide: ",a/b)
    else:
        print("Can't divide by zero")

elif c=="5":
    if b!=0:
        print("Remainder: ",a%b)
    else:
        print("Cannot find remainder with zero")
elif c=="6":
    print("The square root of first no. is: ",math.sqrt(a))
elif c=="7":
    if a>0:
        print("The log of the first number is : ",math.log(a))
    else:
        print("Log of zero or negative numbers is not possible")
else:
    print("Invalid ouput")