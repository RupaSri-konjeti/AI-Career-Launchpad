
# Student Marks and Grade Calculator

a = int(input("enter marks : "))

if a > 100 or a < 0:
    print("invalid")
elif a >= 90:
    print("A")
elif a >= 80:
    print("B")
elif a >= 70:
    print("C")
elif a >= 60:
    print("D")
else:
    print("fail")
