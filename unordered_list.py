from node import Node


class UnorderedList:
    def __init__(self) -> None:
        self.head = None

    def is_empty(self):
        return self.head == None

    def add(self, item):
        temp = Node(item)
        temp.set_next(self.head)
        self.head = temp


mylist = UnorderedList()

mylist.add(3) 
mylist.add(31) 
# mylist.add(71) 
# mylist.add(10) 
# mylist.add(5) 
# mylist.add(1) 
