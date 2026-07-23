print("Select Arthmetic operation\n1.Addittion\n2.Subtraction\n3.Multiplication\n4.Division");


p=input("Enter your choice:")

a=input("Enter first number:")
b=input("Enter second number:")
a=int(a)
b=int(b)


if p=="1":
    print("Sum:",a+b)
elif p=="2":
    if b==0:
        print("cant divide by zero")
    else:
        print("Difference:",a-b)
elif p=="3":
    print("Product:",a*b)
elif p=="4":
    print("Divided value:",a/b)
else:
    print("Invalid choice")





