from pyqueue import Queue


class PQueue:
    def __init__(self) -> None:
        self.items: dict[int, Queue] = {}

    def isEmpyt(self):
        return len(self.items) == 0

    def enqueue(self, item, priority: int = 0):
        if priority not in self.items:
            self.items[priority] = Queue()

        queue = self.items[priority]
        queue.enqueue(item)

    def dequeue(self):
        keys = list(self.items.keys())

        if len(keys) > 0:
            cursor = max(keys)

            myqueue = self.items[cursor]

            val = myqueue.dequeue()

            if myqueue.size() == 0:
                del self.items[cursor]
            return val
        return ""

    def size(self):
        size = 0

        for kye in self.items.keys():
            size = size + self.items[kye].size()
        return size


p = PQueue()


p.enqueue("Hello", 1)
p.enqueue("H", 2)
p.enqueue("E", 5)
p.enqueue("L", 0)
p.enqueue("Sample", 9)
p.enqueue("O", 7)

# print(p.items)
print(p.dequeue())
print(p.dequeue())
print(p.dequeue())
print(p.dequeue())
print(p.dequeue())
print(p.dequeue())
