def calculation (a,b,c):
    if c=="+":
        print(a+b)
    elif c=="-":
        print(a-b)
    elif c=="*":
        print(a/b)
    else:
        print("Enter the valid no.")
a=int(input("Enter the first no."))
b=int(input("Enter the second no."))
c=input("Enter you choice +,-,*,/")
calculation(a,b,c)
