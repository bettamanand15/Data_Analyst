# def is an reserve keyword in python (and it's short for define)
def greet_user():
    print("Hi there!")
    print("Welcome aboard")


print("Start")      # Starting message of the terminal (is the first message of execution)
greet_user()        # first we should define after we should call (the functions)
print("Finish")
print("\n")


# Argument in the programming is the value we supply to a function
""" parameters are the holes or placeholders that we define in our function for receiving information,
arguments are the actual pieces of information that we supply to this functions """



def greet_user(first_name, last_name):       # parameters are defined at functions
    print(f"Hi {first_name} {last_name} !")
    print("Welcome aboard")
          

print("Start")      
greet_user("Mr", "Anand")        # arguments are the values passed to the parameters
print("Finish")
print("\n")



# arguments at function calling are " ordered "
def greet_user(first_name, last_name):       
    print(f"Hi {first_name} {last_name} !")
    print("Welcome aboard")


print("Start")      
greet_user(last_name="Anand", first_name="Mr")        # Setting the positions of the arguments (by using keyword argument)
# we should only pass positional arguments after we pass keyword arguments(of multiple)
greet_user("Mr", last_name="Anand")
print("Finish")
print("\n")
# mostly is it important and helful to use keyword arguments at the time of passing " numerical arguments "




# Return Statement
def square(number):
    print(number * number)


print(square(3))
# By default all functions in python return " None "
# You can change that, so if you have a function that caluclates something, you can return the result by using " return statement "