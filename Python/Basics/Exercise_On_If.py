# Exercise on If Statement

Weight = int(input("Enter the weight: "))
Unit = input("(K)g or (L)bs: ")

if Unit.upper()=='L':
    result = Weight * 0.45
    print("Weight in Kg: ",result)

else:
    result = Weight / 0.45
    print(" Weight in Lbs: ",result)