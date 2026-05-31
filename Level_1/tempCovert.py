def tempConvert(t,unit):
    if unit=='c':
        t=(t * 9/5) + 32
        print("Converted to",t,"°F")
    else:
        t=(t - 32) * 5/9
        print("Converted to",t,"°C")
again=1
while again==1:
    try:
        t=float(input("Enter temperature: "))
        unit=input("Enter current unit(C/F):").lower()
        if unit!='c' and unit!='f':
            print("wrong unit")
        else: 
            tempConvert(t,unit)
    except ValueError:
        print("Please enter a valid number")
    resp=input("Try again? (y/n)").lower()
    if resp=='y':
        again=1
    else:
        again=0
    