class  MyClass:
    def __init__(self, value):
        self.value = value
       
    @classmethod
    def change_value(cls, new_value):
        max_value = max(new_value)
        
        return cls(max_value)
        
    @staticmethod
    def get_max_value(x, y):
        max_value =  max(x, y)
        value = max_value
    
    
    


obj = MyClass.change_value((2,3))

print(obj.value)


