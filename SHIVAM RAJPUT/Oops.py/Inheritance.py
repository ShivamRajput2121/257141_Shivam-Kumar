class Animal:
    def speak(self):
        print("Animal apeaks")
        
class Lion(Animal): #Dog inherits Animal
    def speak(self):
        print("Lion Roars🦁🦁🦁🦁🦁")

lion=Lion()
lion.speak()   