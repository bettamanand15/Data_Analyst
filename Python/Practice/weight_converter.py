weight = int(input("Weight: "))
unit = input("(L)bs or (K)g: ")

if unit.upper() == "L":
        result = weight * 0.45
#        print(result," Kg")
        print(f"you are {result} kilos")

else :
        result = weight / 0.45
#        print(result," L")
        print(f"you are {result} pounds")
