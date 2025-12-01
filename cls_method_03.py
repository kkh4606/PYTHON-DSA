from datetime import date


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    @staticmethod
    def from_FatherAge(name, fatherAge, fatherPersonAgeDiff):
        return Person(name, date.today().year - fatherAge + fatherPersonAgeDiff)
    
    @classmethod
    def from_BirthYear(cls, name, birthYear):
        return cls(name, date.today().year - birthYear)
    
    def display(self):
        print(self.name + "'s age is: " + str(self.age))
        
        

class Man(Person):
    sex = "Female"
    
    
man = Man.from_BirthYear('John', 1985)
print(isinstance(man, Man))


man1 = Man.from_FatherAge('john', 1965, 20)
print(man1.age)
    