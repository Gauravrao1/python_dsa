#frequent insertion 
#ferequent Deltion [each elemnt called node]
class  Node:
        def __init__(self,data):
                self.data = data
                self.next = None
                self.prev = None
def get_LL_forward(head):
        c_node = head
        while c_node:
              print(c_node.data,end='--->')
              c_node = c_node.next
        print('Null')
def get_LL_Backward(Tail):
        c_node = Tail
        while c_node:
              print(c_node.data,end='<---')
              c_node = c_node.next
        print('Null')
node1=Node('Shashank')
node2=Node('Gaurav')
node3=Node('Aditya')
node4=Node('Prince')
node1.next =node2
node2.next =node3
node3.next =node4
node4.prev =node3
node3.prev =node2
node2.prev =node1

get_LL_forward(node1)
get_LL_Backward(node4)
