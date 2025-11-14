# create class named as Rectangle
# there is attributes in it length and width
# there is method named as area which return area o f Rectangle 
# get input from user for a and b
# hint:
# area = length*width
# return area
# l=float(input("Enter length:"))
# w=float(input("Enter width:"))

# area=Rectangle(l,w)

class rectangle:
    def __init__(self, length, width):
        self.length = length 
        self.width = width 
    def area(self):
        return self.length * self.width 
    
length = float(input("Enter the length of the Rectangle: "))
width = float(input("Enter the width of the Rectangle: "))

rect = rectangle(length, width)

print("Area of rectangle:", rect.area())