



#Weight and adult checking game


name = str(input("Please Enter your name: "))

print(f"{name}! welcome to this Health series: ")


age = int(input("Please enter your age as at your last birthday: "))

weight = float(input("Please enter your weight (in Kgs): "))

height = float(input("Please enter your height (in m2): "))





if name:
    
    if age > 30:
        
        print(f"{name} are now above 30 years with an age of {age} year old")
        
        if weight >= 70.0:
            print(f"Mr {name} are an adult that has a weight of {weight} that is big")
            
            if height >= 1.8:
                print(f"{name}!, the fact that you are an adult with much weight of {weight} and your height of {height} makes you too tall  is terrifying!")
            
            else:
                print(f" {name} you are an adult with much weight of {weight} and please you have to level up on your height")
        else:
            print(f"{name} you are an adult please level up your weight of {weight} first")

    else:
        print(f"{name} you are not even up to 30 years of age please! you are just {age} years old")
        
        
else:
    print("Please enter a Name")
