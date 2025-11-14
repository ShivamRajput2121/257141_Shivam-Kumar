#Class
class car:
    def __init__(self,brand,colour):
        self.brand = brand
        self.colour = colour
    
    def drive(self): # Method
        print(f"{self.colour} {self.brand} is driving🚗🚜🚁")
        
#Object
car1 = car("MIG24","Black")
car2 = car("BRAMHASTRA","White")

car1.drive()
car2.drive()
