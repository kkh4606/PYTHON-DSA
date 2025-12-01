class Person:
    def __init__(self, first, last, age) -> None:
        self.first = first
        self.last = last
        self._age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, age):
        if age < 0:
            raise ValueError("Age must be greater than zero")
        self._age = age

    @property
    def email(self):
        return f"{self.first}.{self.last}@email.com"

    @property
    def full_name(self):
        return f"{self.first} {self.last}"

    @full_name.setter
    def full_name(self, name):
        first, last = name.split(" ")
        self.first = first
        self.last = last

    @full_name.deleter
    def full_name(self):
        print("Name delete")
        self.first = None
        self.last = None


person1 = Person("Kyaw", "Htwe", 20)

print(person1.first)
person1.first = "Htwe"
person1.age = -1

person1.full_name = "Moe Myint"

print(person1.first)
print(person1.email)
print(person1.full_name)
print(person1.email)


if hasattr(person1, "first"):
    print("Kyaw")
