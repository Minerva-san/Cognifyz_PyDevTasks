def palindrome(text):
    rev=text[::-1]
    if text==rev:
        return True
    else: 
        return False
text=input("Enter your string: ").lower()
if(palindrome(text)):
    print("Its a palindrome")
else:
    print("Its NOT a palindrome")