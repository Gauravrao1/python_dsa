#Rear fornt enque dequeue FiFo 
#queue Operation
#Enque(adding element)
#Deque(removing element)
#size(finding size of element)
#isEmpty
#queue implimention
class Queue:
        def __init__(self):
                self.items = []
        def enque(self,item):
                self.items.insert(0,item)
        def deque(self):
                return self.items.pop(0)
        def size(self):
                return len(self.items)
        def isEmpty(self):
                return len(self.items) == 0
        def get_result(self):
                print(self.items)
q = Queue()
q.enque('vansh')
q.get_result()
q.enque('Hello')
q.get_result()
q.enque('Gaurav')
q.get_result()