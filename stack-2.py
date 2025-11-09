class Stack:  # Changed class name to follow Python naming conventions
    def __init__(self):  # Fixed constructor name
        self.items = []
    
    def push(self, item): 
        self.items.append(item)
    
    def pop(self): 
        if not self.isEmpty():
            return self.items.pop()
        return None
    
    def peek(self):
        if not self.isEmpty():
            return self.items[-1]
        return None
    
    def size(self): 
        return len(self.items)

    def isEmpty(self):
        return len(self.items) == 0
    
    def get_result(self):
        return self.items

# Example usage
s = Stack()  # Changed to use corrected class name
print(s.get_result())
s.push('Shivam')
print(s.get_result())
s.push('Sharash')
print(s.get_result())
s.push('Priya')
print(s.get_result())
