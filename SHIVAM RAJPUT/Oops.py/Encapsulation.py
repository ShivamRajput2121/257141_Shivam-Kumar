class Person:
    def __init__(self,name,age):
        self.name = name
        self.__age = age  #private property
p1 = Person("Shivam Singh Rajput",19)
print(p1.name)# This will cause an error
print(p1._Person__age)