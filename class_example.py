'''
class -> blueprint of the entire file
'''
'''
pass -> its under construction
break -> used for the loop 
continue -> 1 step ahead continuing the loop
'''
class class_name:
    def greet(name):
        return f"Welcome {name}"
    def goodbye(name):
        return f"Goodbye {name}"

# object name p1
'''
objects -> p1, p
class -> class_name
methods -> greet, goodbye
argument -> karan
'''
# p1 = class_name.greet("karan")
# p = class_name.goodbye("karan")
# print(p1 ,"\n", p)

'''
OOPs concept -> object oriented programming
OOP have 4 pillar
- encapusulation -> Private data
- polimorphism -> different child same methods 
- abstraction -> hiding interial implementation
- inheritance -> one class can inherit properties and method of another class
'''
# construction -> a method name having same class name
'''
constructor will be used when you want to run the function
automatically withoout calling any behaviour.
'''
'''
setter and getter
set ->  making the arguments in the encrypt fomat for unacceable for different user
get -> taking the arguments
'''
class vechile:
    def __init__(self, v_name, brand, model=2000):
        self.v_name = v_name
        self.brand = brand
        self.model = model
    def mailache(self):
        return f"{self.v_name} has 45 mailache"

print(vechile("Toyota","Hulux").mailache())

# encaptulation
'''
private -> data private 
public ->  public 
protected -> private as with encrypted format
'''
'''
default value -> in an object if any arguments not needed then
default parameter will throw the result
'''
class engine:
    def __init__(self, engine_name, model_number, oil=0 ):
        self.__engine_name = engine_name # private
        self.model = model_number # public 
        self.__oil_ = oil # protected
    def brand(self):
        return f"{self.__engine_name} and {self.__oil_} , {self.model}"
eng1 = engine("h1",145).brand()
print(eng1)
# abstraction -> hiding implementation of parent class to child class
'''
let assume that our class_name is parent class
class_name --> parent class
name --> child class
'''
from abc import abstractmethod
class name(class_name):
    @abstractmethod
    def greet(name):
        return f"Welcome to ISTN ,{name}"
p1 = name.greet("karan")
print(p1)

# polimorphism -> diffrent child or parent class have same methods but all have different behaviours
class cat:
    def sound():
        return "MEOW"
class dog:
    def sound():
        return "BARK"
class cow:
    def sound():
        return "I am cooooow"

animals = [cat, dog, cow]

for animal in animals:
    print(animal.sound())

#inheritance
'''
let assume that engine is our parent class
engine --> parent class
bike --> child class
'''
class bike(engine):
    def engine_setup(self):
        return f"{self.model}"
# we get that the private will not access in child class so we need to follow only parent class to reedem the value of private variable
b1 = bike("T1","h45").engine_setup()
print(b1)
'''
data class
super class
'''
# data class
class data:
    name : int
    address : str
    username : str
    height : float
# super class
class car(engine):
    def brake(self):
        super().__engine_name()