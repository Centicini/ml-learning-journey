

# def greeting():
#     print("Good Afternoon David")


# def use_function(func):
    
#     print("Before the Function")
    
#     func()
    
#     print("Oya After the function")
    
    

# use_function(greeting)


# Example 1 - Function as an Argument 



# def calculate():    
#     print(20 + 10)

# def run_task(task):
#     task()


# run_task(calculate)
    
    
    


# Example 2 

# def calculate():
#     print(20 + 10)
    

# def show_message():
#     print("Calculation completed")

# def run_task(task):
#     task()
    

# run_task(show_message)

    



# TWO FUNCTIONS


# def add():
#     print(5 + 5)
    
# def multiply():
#     print(5 * 5)


# def run_task(task):
    
#     task()
    

# run_task(add)
# run_task(multiply)



# FUNCTION CHOOSES ANOTHER FUNCTION

# def morning():
#     print("Start work")
    
# def evening():
#     print("Finish work")

# def schedule(task):
#     print("Running scheduled task:")
#     task()
    

# schedule(morning)
# schedule(evening)


# Passing data AND a function


# def double(number):
#     return number * 2



# def process(value, operation):
#     result = operation(value)
    
#     print(result)    
# # process(8, double)





# # A Function that Normalises a number

# def normalize(number):
    
#     return number / 100



# def conduct(num, func):
    
#     solution = func(num)
    
#     print(solution)
# conduct(89, normalize)

  


# Another Operation


# def square(number):    
#     return number * number

# def process(value, operator):   
#     result = operator(value)    
#     return result




# final = process(9, square)

# print(final)


#Function inside another Function
# def create_message():
#     def message():
        
#         print("your report is ready")        
#     message()

# create_message()











# Inner Function returned



# def create_task():
    
#     def task():
        
#         print("Processing data")
    
#     return task


# my_task = create_task()


# my_task()






# def modify(function):
    
#     def new_function():
        
#         print("Starting")
        
#         function()
        
#         print("Finished")
        
#     return new_function()


# def calculate():
#     print("Calculating 100 + 50")
    


# new_calculate = modify(calculate)


# new_calculate()











def modify(function):
    
    def new_function():
        
        print("Starting")
        
        function()
        
        print("Finished")
        
    return new_function



def calculate():
    print("Calculating")



calculate = modify(calculate)
    

calculate()





# Results will be
