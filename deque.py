class Deque:
        def __init__(self):
                self.items = []

        def is_empty(self):
                return len(self.items) == 0

        def add_front(self, item):
                self.items.insert(0, item)

        def add_rear(self, item):
                self.items.append(item)

        def remove_front(self):
                if self.is_empty():
                        raise IndexError("Deque is empty")
                return self.items.pop(0)

        def remove_rear(self):
                if self.is_empty():
                        raise IndexError("Deque is empty")
                return self.items.pop()

        def size(self):
                return len(self.items)

        def peek_front(self):
                if self.is_empty():
                        raise IndexError("Deque is empty")
                return self.items[0]

        def peek_rear(self):
                if self.is_empty():
                        raise IndexError("Deque is empty")
                return self.items[-1]

if __name__ == "__main__":
        dq = Deque()
        dq.add_rear("GAURAV")
        dq.add_front("RAO")
        dq.add_rear("GOLU")
        print("Deque:", dq.items)
        print("Removed from front:", dq.remove_front())
        print("Removed from rear:", dq.remove_rear())
        print("Deque after removals:", dq.items)