class Queue:
    def __init__(self) -> None:
        self.items: list = []

    def isEmpyt(self):
        return len(self.items) == 0

    def enqueue(self, item):  # insert item in index 0
        self.items.insert(0, item)

    def dequeue(self):  # get the first item
        return self.items.pop()

    def size(self):
        return len(self.items)


q = Queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)

if __name__ == "__main__":
    print(q.dequeue())
