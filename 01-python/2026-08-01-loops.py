

# count = 0

# password = "David1234"

# while count <= 6:
    
#     code = str(input("Enter your password: "))
    
#     if code == password:
#         print("Welcome to Nokia World")
        
#         break

#     else:
#         print("Try again later")
        
        
#     count = count + 1
    
#     if count == 4:
        
#         print("You have 2 trials left")
        
#     if count == 6:


#         print("Thank you for trying you have been blocked!")
        
#         break
        
        
        
#Password App


while True:
    
    name = str(input("Enter your Name: "))
    age = int(input("Enter your Age: "))
    
    passkey = input("Register a Password: ")
    
    
    new_passkey = input("Enter your password again: ")
    
    
    if passkey == new_passkey:
        
        print(f"{name}! Welcome to this program")
        
        break
    
    else:
        print(f"{name}! Your password does not match! kindly enter correct matching password to proceed!")
