
from datetime import  date
class Student:
    def __init__(self, name, age, year):
        self.name = name
        self.age = age
        self.year = year
        
    @classmethod
    def calcualte_age(cls,name,  age):
        return cls(name, age, date.today().year - age)
    
    
    @staticmethod
    def show_student_info(name, age, year):
        return f"name : {name}\nage : {age}\nyear : {year}"
    
    
    


student1 = Student.calcualte_age("Kyaw Kyaw Htwe", 25)

print(f"student1 was born in the year {student1.year}")

print(student1.show_student_info("kyaw kyaw Htwe", 25, 2000))