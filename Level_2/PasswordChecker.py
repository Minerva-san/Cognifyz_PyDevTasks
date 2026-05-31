def validator(password):
    if len(password) < 6:
        return False
    if not any(char.isupper() for char in password):
        return False
    if not any(char.islower() for char in password):
        return False
    if not any(char.isdigit() for char in password):
        return False
    if not any(char in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/" for char in password):
        return False
    return True
while True:    
    password = input("Enter a password: ")
    if validator(password):
        print("Password is valid.")
        break
    else:        
        print("Password is invalid. Please try again.")
