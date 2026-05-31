def calculator(n1,n2,o):
    if o=='+':
        res=n1+n2
    elif o=='-':
        res=n1-n2
    elif o=='*':
        res=n1*n2
    elif o=='/':
        if n2 == 0:
            return "Cannot divide by zero"
        res=n1/n2
    elif o=='%':
        res=n1%n2
    else:
        res=0
    return res

again=1
while again==1:
    try:
        oplist=['+','-','*','/','%']
        num1=float(input("Enter number: "))
        num2=float(input("Enter number: "))
        op=input("Enter operator(+,-,*,/,%): ")
        if op not in oplist:
            print("wrong operator")
        else: 
            print("Your result: ",calculator(num1,num2,op))
    except ValueError:
        print("Please enter a valid number")
    resp=input("Try again? (y/n)").lower()
    if resp=='y':
        again=1
    else:
        again=0
