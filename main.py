from abc import ABC, abstractmethod
#abstract class
class Animal(ABC):
    #abstract method
    @abstractmethod
    def sound(self):
        pass #blank method-used to display the sound produced by an animal
#child class
class Dog(Animal):
    def sound(self):
        return "A dog barks."
class Cat(Animal):
    def sound(self):
        return "A cat meows."
#obj-execute the class method
d=Dog()
c=Cat()
print(d.sound())
print(c.sound())