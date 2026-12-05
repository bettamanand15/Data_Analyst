try:
    age = int(input("Age: "))
    income = 20000
    risk = income/age
    print("Your age is: ",age)
    print(risk)

except ZeroDivisionError:
    print("Age should not be 'zero' ")
except ValueError: 
    print("Invalid value! Enter the correct value.")