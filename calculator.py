print("====== Simple Calculator ======")

num1=float(input("Enter your first number: "))
num2=float(input("Enter your second number: "))

print("press 1 for Addition \npress 2 for Subtraction \npress 3 for Multiplication \npress 4 for Division")

choice=int(input("Enter your choice between 1-4: "))

if (choice==1):
    print(num1+num2)
elif (choice==2):
    print(num1-num2)
elif (choice==3):
    print(num1*num2)
elif (choice==4):
    print(num1/num2)
else:
    print("Invalid input")