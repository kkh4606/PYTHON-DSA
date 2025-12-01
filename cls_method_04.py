from datetime import date

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    @classmethod
    def fromBirthYear(cls, name, year):
        return cls(name, date.today().year - year)
        
    @staticmethod
    def isAdult(age):
        return age >= 18
        
        
        

# creating an instance using the constructor
person1 = Person('Kyaw Kyaw Htwe', 25)

# creating an instance using clas mehtod
person2 = Person.fromBirthYear('Moe Moe Myint', 2002)


print(f"Person1 Age : {person1.age}")
print(f"Person2 Age : {person2.age}" )


print(f"Is person1 is an adult ? {'Yes' if person1.isAdult(person1.age) else 'No'}")

print(f"Is person2 is an adult ? {'Yes' if person1.isAdult(person2.age) else 'No'}")