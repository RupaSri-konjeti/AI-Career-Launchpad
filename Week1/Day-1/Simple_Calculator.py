#Simple Calculator
a = int(input("enter a number"))
b = int(input("enter number two"))
c = input("enter the operator ")
if c == "+" :
    print(a+b)
elif c == "-" :
    print(a-b)
elif c == "/":
   if b==0:
       print("cant be divide with zero")
   else:
       print(a/b)
elif c=="*":
    print(a*b)
else:
    print("invalid")
