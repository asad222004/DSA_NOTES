# """Linked lists"""

# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None

# class Linkedlist:
#     def __init__(self):
#         self.head = None
#     def printlist(self):
#         current = self.head
#         while current:
#             print(current.data)
#             current= current.next
#     def size(self):
#         count = 0
#         current = self.head
#         while current:
#             count+=1
#             current= current.next
#         print(count," is size of list")
#     def search(self, key):
#         current = self.head
#         while current:
#             if current.data == key:
#                 print(key, " is at ", current)
#                 return
#             current= current.next
#         print(key , " is not present in the list")      
#     def push(self,newdata):
#         newnode= Node(newdata)
#         newnode.next = self.head
#         self.head = newnode  
#     def insertafter(self, prevnode, newdata):
#         if prevnode is None:
#             print("enter the correct node")
#             return
#         newnode = Node(newdata)
#         newnode.next = prevnode.next
#         prevnode.next = newnode

#     def append(self, newdata):
#         newnode= Node(newdata)
#         if self.head is None:
#             self.head = newnode
#             return
#         current= self.head
#         while current.next:
#             current= current.next
#         current.next = newnode
    
#     def deletebynode(self,key):    
#         if self.head is None:
#             print("list is empty")
#             return
#         current= self.head
#         if key == current.data:
#             self.head = current.next
#             return
#         prev= None
#         while current:
#             if current.data== key:
#                 prev.next=current.next
#                 return
#             prev=current
#             current=current.next
#         print("value is not found in the list")
#     def deletebyposition(self,position):
#         if self.head == None:
#             print("list is empty")
#             return
#         if position < 0:
#             print("Invalid position")
#             return
        
#         current = self.head
#         if position == 0:
#             self.head= current.next
#             current= None
#             return
#         for i in range(position-1):
#             current= current.next
#             if current is None:
#                 print("list is not complete")
#                 return
#         if current.next is None:
#             print("list is not complete")
#             return
#         current.next = current.next.next


# llist= Linkedlist()    
# first = Node(0)
# second = Node(1)
# third = Node(2)
# llist.head = first
# first.next=second
# second.next = third
# print(llist.head.data)
# llist.push(-1)
# llist.append(3)
# llist.insertafter(llist.head.next,3)
# llist.printlist()
# llist.size()
# llist.search(0)
# llist.deletebynode(3)
# llist.printlist()
# llist.deletebyposition(2)
# llist.printlist()



"""DLL"""

# class Node:
#     def __init__(self,data):
#         self.data = data
#         self.next = None
#         self.prev = None
# class DLinkedlist:
#     def __init__(self):
#         self.head = None
#         self.tail= None   
#     def printforward(self):
#         current= self.head
#         while current:
#             print(current.data)
#             current= current.next
#     def printbackward(self):
#         current = self.tail
#         while current:
#             print(current.data)
#             current = current.prev
#     def push(self,newdata):
#         newnode = Node(newdata)
#         if self.head is None:
#             self.head= newnode
#             self.tail = newnode
#             return
#         self.head.prev = newnode
#         newnode.next = self.head
#         self.head= newnode
#     def append(self, newdata):
#         newnode= Node(newdata)
#         if self.head is None:
#             self.head= newnode
#             self.tail=newnode
#             return
#         self.tail.next= newnode
#         newnode.prev= self.tail
#         self.tail= newnode
#     def insertafter(self,prevnode,newdata):
#         if prevnode is None:
#             print("enter the correct node")
#             return
#         newnode=Node(newdata)
#         newnode.next=prevnode.next
#         newnode.prev=prevnode
#         if prevnode.next is not None:
#             prevnode.next.prev= newnode
#         else:
#             self.tail= newnode
#         prevnode.next= newnode
#     def insertbefore(self,node,newdata):
#         if node is None:
#             print("enter the correct node")
#             return
#         newnode= Node(newdata)
#         newnode.next=node
#         newnode.prev=node.prev
#         if node.prev is not None:
#             node.prev.next=newnode
#         else:
#             self.head = newnode
#         node.prev=newnode

#     def deleteatfront(self):
#         if self.head is None:
#             print("the list is empty")
#             return
#         if self.head==self.tail:
#             self.head=None
#             self.tail=None
#             return
#         self.head=self.head.next
#         self.head.prev= None
#     def deleteatend(self):
#         if self.head is None:
#             print("list is empty")
#             return
#         if self.head==self.tail:
#             self.head= None
#             self.tail=None
#             return
#         self.tail= self.tail.prev
#         self.tail.next= None
#     def deleteatmiddle(self,current):
#         if current is None:
#             print("No value at this place")
#             return
#         if current.prev is not None:
#             current.prev.next = current.next
#         else:
#             self.head = current.next
#         if current.next is not None:
#             current.next.prev = current.prev
#         else:
#             self.tail = current.prev
#         current.next = None
#         current.prev = None


# Dll = DLinkedlist()
# first= Node(0)
# second = Node(1)
# third = Node(2)
# Dll.head = first
# first.next = second
# second.prev = first
# second.next = third
# third.prev = second
# Dll.tail = third

# Dll.printforward()
# print("==========")
# Dll.printbackward()
# print("==========")
# Dll.push(2)
# Dll.printforward()
# print("==========")
# Dll.append(3)
# Dll.printforward()
# print("==========")
# Dll.insertbefore(second, 5)
# Dll.printforward()
# print("==========")
# Dll.insertafter(second, 6)
# Dll.printforward()
# print("==========")
# Dll.deleteatfront()
# Dll.printforward()
# print("==========")
# Dll.deleteatend()
# Dll.printforward()
# print("==========")
# Dll.deleteatmiddle(second)
# Dll.printforward()
# print("==========")


"""CLL"""
# class Node:
#     def __init__(self,data):
#         self.data = data
#         self.next= None
# class CircularLL:
#     def __init__(self):
#         self.head = None
#         self.tail= None
#     def printCLL(self):
#         current = self.head
#         if current is None:
#             print("list is empty")
        
#         while current:
#             print(current.data)
#             current= current.next
#             if current == self.head:
#                 break
#     def add(self, data):
#         newnode= Node(data)
#         if self.head is None:
#             self.head= newnode
#             self.tail= newnode
#             newnode.next = self.head
#         else:
#             self.tail.next =newnode
#             self.tail = newnode
#             self.tail.next= self.head

#     def delete(self):
#         if self.head is None:
#             print("list is empty")
#             return
#         if self.head == self.tail:
#             self.head = None
#             self.tail = None
#             return
#         self.head = self.head.next
#         self.tail.next = self.head

            
# CLL= CircularLL()
# CLL.add(0)
# CLL.add(1)
# CLL.add(2)
# CLL.add(3)
# CLL.add(4)

# CLL.printCLL()
# CLL.delete()
# CLL.printCLL()

