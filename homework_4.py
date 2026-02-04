class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

class Driver(Person):
    def __init__(self, drivers_license, name, age):
        self.drivers_license = drivers_license
        super().__init__(name, age)

person_1 = Person("Mark", 30)
print("Person: ")
print(person_1.name)
print(person_1.age)

driver_1 = Driver("1233455", "Sofia", 27)
print("Driver: ")
print(driver_1.name)
print(driver_1.age)
print(driver_1.drivers_license)