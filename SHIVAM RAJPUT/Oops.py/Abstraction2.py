from abc import ABC, abstractionmethod
 class vehicle(ABC)
    def start(self):
        pass
    
class Car(vehicle):
    def start(self):
        print("Car started")
        
class Bike(vehicle):
    def start(self):
        print("Bike started")
        
vehicles = [Car(),Bike()]
for v in vehicles:
    v.start()