class Person:

    def __init__(self, name):
        self.name = name    # we're setting name attribute of the current object, to the name argument passed to this method (self references the current object)

    def talk(self):
        print(f"Hi, i am {self.name}")

person = Person("Anand")
person.talk()

bob = Person("Bob")
bob.talk()