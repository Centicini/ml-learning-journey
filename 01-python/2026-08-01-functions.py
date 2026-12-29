
# Use a Function to Create a Security System


# # def security_system():

# #     age = int(input("Enter your age as at your last birthday: "))
    
# #     return name, age


# def unlockPhone():
#     name = str(input("Kindly enter your name: "))

    
#     count = 0
    
#     passkey = 12345
    
#     while count <= 5:
        
        
#         password = int(input(f"{name}! Please Enter your password: "))
        
#         if password == passkey:
            
#             print(f"Welcome {name} You have successfully Unlocked the Phone!")
            
#             break
        
#         else: 
#             print(f"Wrong password {name}! Kindly try again later")
        
#         count +=1
        
#         if count == 3:
#             print("Listen to me my friend, you have 2 trials left")
            
#         if count == 4:
#             print("Listen to me my friend, you have 1 trials left")
            
#         if count == 5:
#             print("You are done for now! You have been banned!")
            
#             break    
        
# def registerUser():
    
    
#     name = str(input("Kindly enter your name Again: "))
#     age = int(input(f"Welcome {name}, Kindly enter your age as at your last birthday: "))
    
#     location = str(input(f"{name} where do you live?: "))
    
#     blood_pressure = float(input(f"{name} what is your blood pressure: "))
    
#     last_checkup = str(input("When was your last body checkup: "))
      
    
#     return name, age, location, blood_pressure, last_checkup
  
  
  


# unlockPhone()


# a, b , c, d, e = registerUser()










def security_system():
    
    user_name = str(input("Enter your user_name: "))
    passkey = int(input(f"{user_name} please enter a passowrd you will be using for this phone: "))
    
    def basic_details():
        
        while True:
            
            
            
            age = int(input(f"{user_name}! please enter your age as at last birthday: "))
            
            new_passkey = int(input(f"{user_name} please confirm your new passowrd again: "))
            
            
            if new_passkey == passkey:
                
                print("Correct Password!")
                
                break
            
            else:
                
                print("Password does not match! please enter it again")
                
    
    basic_details()
        

        
        
    
    count = 1
    
    while count < 6:
        print("Welcome to this particular Health Checker App!")
        
        login_password: int(input(f"Hello {user_name} kindly Enter your password: "))
        
        if login_password == passkey:
            print("Login Successful!")
            break
            
        else:
                
            print("You forgot your password! Kinly try again")
                
            count += 1
                
            if count == 3:
                print(f"Hello {user_name} you have 2 trials left!")
                    
            if count == 4:
                print(f"Hello {user_name} you have 1 trial left")
                    
            if count == 5:
                print("You have been banned from this phone! Kindly contact our Support for Assistance!")
                    
                break
        
    
        
        
security_system(
    
)
