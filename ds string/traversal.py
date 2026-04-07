class node:
    def __init__(self, data):
        self.data = data
        self.next = None



class linkedlist:
    def __init__(self):
        self.head = None

        
    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")
        
        
    
    def insert_begin(self, data):
        new_node = node(data)
        new_node.next = self.head
        self.head = new_node
        
        
        
    def insert_end(self, data):
        new_node = node(data)
        
        if self.head is None:
            self.head = new_node
            return
        
        temp = self.head
        while temp.next:
            temp = temp.next
            
            temp.next = new_node
            
            
            
            
    def delete_begin(self):
        if self.head is None:
            print("List is empty")
            return
        
        self.head = self.head.next
        
           
    def delete_end(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next is None:
            self.head = None
            return

        temp = self.head
        while temp.next.next:
            temp = temp.next

        temp.next = None
        
        
        
        
ll = linkedlist()


ll.insert_end(10)
ll.insert_end(20)
ll.insert_end(30)

print("Original list:")
ll.traverse()


ll.insert_begin(5)
print("After insert at beginning:")
ll.traverse()


ll.insert_end(40)
print("After insert at end:")
ll.traverse()


ll.delete_first()
print("After delete first:")
ll.traverse()


ll.delete_last()
print("After delete last:")
ll.traverse()
