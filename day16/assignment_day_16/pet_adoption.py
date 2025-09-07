class Pet:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age
        self.__adopted = False
    
    def get_info(self):
        print(f"Pet Name: {self.__name}")
        print(f"Pet Age: {self.__age}")
    
    def adopt_pet(self):
        self.__adopted = True
    
    def is_adopted(self):
        return self.__adopted

class Dog(Pet):
    def __init__(self, name, age):
        super().__init__(name, age)
    
    def bark(self):
        print("Woof!")

class Cat(Pet):
    def __init__(self, name, age):
        super().__init__(name, age)
    
    def meow(self):
        print("Meow!")

class Person:
    def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number
    
    def get_details(self):
        print(f"Name: {self.name}")
        print(f"Phone Number: {self.phone_number}")

pet1 = Dog("Buddy", 3)
pet2 = Cat("Luna", 2)
per = Person("Anita", "999999210")

print("Before adopting")
print("-" * 15)
pet1.get_info()
print(f"Adopted: {pet1.is_adopted()}")
print("-" * 30)
pet2.get_info()
print(f"Adopted: {pet2.is_adopted()}")
print("\n")

print("Person adopting the pet")
per.get_details()
print("\n")

pet1.adopt_pet()

print("After adopting")
print("-" * 15)
pet1.get_info()
print(f"Adopted: {pet1.is_adopted()}")
print("-" * 30)
pet2.get_info()
print(f"Adopted: {pet2.is_adopted()}")
print("\n")
