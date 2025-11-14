class Snake:
    def sound(self):
        return "Hiss🐍🐍🐍🐍🐍"
    
class Cat:
    def sound(self):
        return "Meow🐶🐶🐶🐶🐶"
    #Polymorphism in action
for animal in [Snake(),Cat()]:
    print(animal.sound())