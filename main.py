x=int(input("enter your first number"))
n=int(input("enter your second number"))
try:
    if x%n==0:
        print("divisbile")
    else:
        print(" not divisble")
except:
    print("Error check")
finally:
    print("Good job")