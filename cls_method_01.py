class Student:
    name = "GeeksForgeeks"
    
    
    @classmethod
    def print_name(cls):
        print("The name is : ", cls.name)
        
        
        
        


std1 = Student()

Student.print_name()