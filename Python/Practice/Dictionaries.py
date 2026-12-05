# Dictionaries does n't contains Duplicate values (which are know as same key's) , in other words dictionaries(key's) should be unique
# Dictionaries Contain Key's and Values     Ex: { "name" : "xyz" }

Customer = {
    "name" : "Anand",
    "age" : 19,
    "Is_verified" : True
}

""" print(Customer["birthdate"]) """  # and if Customer["birthdate"] also (key error)   # It is an Key Error

print(Customer["age"])
print (Customer.get("birthdate", "Aug 15 2006"))        # Accessing Default value

""" NOTE : None is an object that represents absence of value (In get method)) """

# We can change Value's of Key's and Can add New Key's and Value's to the Dictionary
Customer["name"] = "Anand.B"
Customer["gmail"] = "anand@gmail.com"

print(Customer["name"])
print(Customer.get("gmail"))