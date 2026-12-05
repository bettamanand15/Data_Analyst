# We can use classes to define new types to model real concepts

""" mve, draw, get_distance """

class Point:
    def move(self):
        print("move")
    def draw(self):
        print("draw")
    
point1 = Point()
point1.move()
# Here, x and y are attributes
point1.x = 10   
point1.y = 20

print(point1.x)


# Here, each object is instance of our points class
point2 = Point()
print(point2.x)
