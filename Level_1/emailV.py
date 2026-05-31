def emailV(email):
    if '@' not in email:
        return False
    
    parts=email.split('@')
    if len(parts)!=2:
        return False
    user=parts[0]
    dom=parts[1]
    if '.' not in dom:
        return False
    if user=="" or dom=="":
        return False
    return True

email = input("Enter email address: ")
if emailV(email):
    print("Valid email address")
else:
    print("Invalid email address")
