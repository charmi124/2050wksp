class Node:
    def __init__(self, data, next = None):
        self.data = data
        self.next = next
    
class linkedlist:
    def __init__(self, head, tail):
        self.head = head 
        self.tail = tail 
        self._size = 0 #linkedlist is empty so its initialized to 0 
    
    def append(self, Node):
        if self._size == 0:
            self.head = Node
            self.tail = Node 

        self._size += 1

        self.tail.next = Node
        self.tail = Node 


        