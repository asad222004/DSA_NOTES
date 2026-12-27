# print(abs(6))   
# print(abs(-6)) #changes negative to positive


"""STRINGS are immutable"""
# print(str1.replace("is", "was")) #replaces the first string with second string
# print(str1.replace("21", "was"))

# print(str2.find("3")) #finds the index of the first occurrence of the specified value

# print(str2[2:5]) #slices the string from index 2 to 4

# """type casting( changing the data type of a variable (implicit termed as coercion and explicit, 
#  often referred to as casting))"""""
# print(type(4)) #prints the type of the variable

# # implicit type casting( automatically converting one data type to another)
# x = 5
# y = 2.0
# z = x / y
# print(type(z)) 

# # explicit type casting( manually converting one data type to another( user-defined))
# x= 5
# y = "Asad"
# # z= s+y gives type error because we cannot add int and str
# z = str(x) + y
# print(type(z))

# """Python is a high level programming language which is:

# 1.Interpreted 
# a language in which code is executed by an interpreter.
# - Python uses an interpreter to execute your code.
# - It generally executes instructions at runtime.
# - You don't normally need to compile the entire program manually before running it.

# 2.Interactive
# allows you to write and execute code directly, one instruction at a time, and see the result immediately.
# - You don't need to write a complete program.
# - You can test small pieces of code.
# - Python provides an interactive shell (Python REPL).

# 3.Object-Oriented
# is a programming approach based on classes and objects.
# - A class is a blueprint or template.
# - An object is an instance of a class.
# - Objects can contain data and functions.

# 4.Dynamic programming language (meaning that the data types are checked at runtime)

# 5.Open source model (meaning that the source code is freely available and can be modified and distributed by anyone)"""

# #variables (are immutable)

# x,y,z =1,2,3
# print(x+y)
# print(x-y)
# print(x*y)
# print(x/y) #gives float value
# print(x//y) #gives integer value( uses floor division)
# print(x%y)

# # The ceil() function returns the smallest integer that is greater than or equal to the given number.
# # In simple words, it rounds a number upward to the nearest integer.

# import math
# print(math.ceil(4.277)) #returns 5
# print(math.ceil(-4.277)) #returns -4

# # The exp() function calculates the exponential value of a number.
# print(math.exp(1)) #returns e (Euler's number) 

# # Floating Absolute Value
# # The fabs() function also returns the absolute value of a number, just like abs().
# # However, fabs() always returns the result as a floating-point number (decimal form).
# print(math.fabs(-4.277)) #returns 4.277
# print(math.fabs(-4)) #returns 4.0

# # The floor() function returns the largest integer that is not greater than the given number.
# # In simple words, it rounds a number downward to the nearest integer.
# print(math.floor(98.87)) # returns 98
# print(math.floor(-98.87)) # returns -99

# # The log() function returns the natural logarithm of a number.
# # Natural logarithm means logarithm with base e, where e is approximately 2.71828.
# print(math.log(2.71828)) # returns 1.0

# # The log10() function returns the logarithm of a number with base 10.
# print(math.log10(100)) # returns 2.0

# print(max(1, 2, 3, 4, 5)) #returns the maximum value
# print(min(1, 2, 3, 4, 5)) #returns the minimum value

# # conditional statements
# s=int(input("enter the number: ")) 
# if (s>3):
#     print("s is greater than 3")
# elif(s==3):
#     print("s is equal to 3")
# else:
#     print("s is less than 3")

# # for statements
# s= [1,2,3,4,5]
# for num in s:
#     print(num) #prints all the numbers in the list
#     print(s) #prints the whole list 5 times because the print(s) is inside the for loop

# for num in s: #gives the number in the list
#     if (num%2==0):
#         print(num,"is even")
#     else:
#         print(num,"is odd")

# for i in range(len(s)): # gives the postion of the number in the list
#     if (s[i]%2==0):
#         print(i,"postion is even")
#     else:
#         print(i, "postion is odd")

# print(list(range(0,10))) #gives the range of numbers from 0 to 9
# print(list(range(0,10,2))) #gives the range of numbers from 0 to 9 with a step of 2

# # While loop is used to iterate over a block of code as long as the test expression(condition) is true.
# s=5
# while (s>0):
#     print(s)
#     s-=1 #decreases the value of s by 1

# s="AhSAD ALI"  #break statement ends the program as then doesn't move onward if the condition becomes true
# i =len(s)-1
# while (i>=0):   #print the string in reverse order
#     if(s[i]=="h"):
#         break
#     else:
#         print(s[i])
#     i-=1

# for x in s: #prints the string in forward order
#     if(x=='h'):
#         break
#     else:
#         print(x)

# for x in s:
#     if(x=='h'):
#         continue
#     else:
#         print(x) #skips the letter h and prints the rest of the string

# #The pass statement is a null operation (nothing happens when it executes).
# #It creates minimal classes( empty classes with no methods or attributes)
# for x in s:
#     if(x=='h'):
#         pass
#     else:
#         print(x) #skips the letter h and prints the rest of the string

# # Trying to access a character in a string out of the index range will raise an IndexError( : is slicing operator) if index is float then type error
# str ="strictly"
# print(str[0:3]) #prints the first 3 letters of the string
# print(str[3:]) #prints the string from index 3 to the end
# print(str[:3]) #prints the first 3 letters of the string
# print(str[:]) #prints the whole string
# print(str[0:-1])
# print(str[-2:-1])
# print(str[-1]) #prints the last letter of the string
# print(str[0:-1:2]) #prints the string from index 0 to the second last letter with a step of 2

# we can delete a total string but can not change or delete a character in it because strings are immutable we can also update a string 
# del str
# str = "ASAD ALI AD"
# str1 ="asad Ali"
# newstr = (str[:5] + "RAJPUT") 
# print(newstr)

# print(str.find("AD",0,1)) #gives -1 because the string "AD" is not found in the range of index 0 to 1
# print(str.find("AD",0,5))
# print(str.rfind("AD",0)) #finds the last occurrence of the specified value 9

# if (str.startswith("AS")):
#     print("true")
# if (str.endswith("AD")):
#     print("true")
# if (str.isupper()): #these check whether the string is in upper case or lower case for all the letters in string
#     print("true")
# if (str1.islower()):
#     print("true")
# else:
#     print("false")

# print(str.capitalize()) #makes first letter capital just
# print(str.upper()) #makes all letters capital
# print(str.lower()) #makes all letters lowercase
# print(str.swapcase()) #makes all letters uppercase to lowercase and vice versa
# print(str.title()) #make 1st letter of each word capital
# print(str.count("A")) #counts the number of occurrences of the specified value
# print(str.count("A",0,5)) #counts the number of occurrences of the specified value in the range of index 0 to 5
# print(str.center(22,'-')) #centers the string in a field of 22 characters wide and fills the rest with the specified character
# print(str.rjust(22,'-')) #right justifies the string in a field of 22 characters wide and fills the rest with the specified character
# print(str.ljust(22,'-')) #left justifies the string in a field of 22 characters wide and fills the rest with the specified character

# str = "ASAD ALI"
# str1= "is21"
# str2 = "1234567"
# str3 = "asadali"
# str4 = "    "
# print(str1.isdigit()) #checks if string is digit or not gives false because the string contains letters and numbers
# print(str2.isdigit())
# print(str.isalpha()) #checks if string have just alphabets not numbers or special characters or spaces
# print(str3.isalpha())
# print(str1.isalnum()) #checks if string have just alphabets and numbers not special characters or spaces
# print(str3.isalnum())
# print(str4.isspace()) #checks if string have just spaces not alphabets or numbers or special characters
# print(str.isspace())
# print(str4.join(str)) #joins the string with the specified string
# #A    S    A    D         A    L    I
# print(str.max()) #finds the maximum character in the string(based on ASCII value)
# print(str.min())

# str= "--ASAD ALI--"
# print(str.strip('-'))
# print(str.lstrip('-'))
# print(str.rstrip('-'))

"""ARRAYS ,[]-> is an index operator and index must be integer
is mutable
Is collection of homogeneous elements in contiguous memory locations( Contiguous memory means
that a program or process is stored in one continuous block of memory locations.
In simple words, all the required memory locations are placed next to each other without gaps).
A user can treat lists as arrays. However, user cannot constraint the type of elements stored in a list. 
If you create arrays using the array module, all elements of the array must be of the same type
->methods for addition in arrays:
1.Appened
2.insert
->methods to remove
1.Remove
2.Pop
"""

import array as arr
# array1 =arr.array('d',[1.2,2.9,3.6,4.5,5.9])
# array2 =arr.array('i',[1,2,3,4,5])
# print(array2)
# for i in array2:
#     print(i) #prints the elements of the array
# print(array2)
# array1.insert(2, 6.7) #inserts the element at the specified index
# print(array1)
# array1.append(8.9) #adds element at the end of the array
# print(array1)

# x=arr.array('i',[])
# print(x)
# for i in range(6):
#     x.append(int(input("Enter the number: "))) #adds the elements to the array
# print(x)

# x =arr.array('i',[])
# z = True
# while (z==True):
#     num = int(input("Enter the number: "))
#     z = input("Do you want to add more numbers? (y/n): ")
#     x.append(num)
#     if (z.lower()=='n'):
#         z=False
#     else:
#         z=True
# print(x)


# a =arr.array('i',[1,2,3,4,5,6])
# print(a[::-1]) # prints the list in reverse order
# print(a.index(3)) #gives the index of the specified value in its 1st occurrence
# a[1]=0 #changes the value at the specified index
# print(a)
# a.remove(4) #removes the value 4 present at any 1st index 
# print(a) 
# a.pop(0) # removes the element at index 0 by default removes the last element
# print(a)
# a.pop()
# print(a)

"""LISTS
can store the non-homogeneous data and are mutable 
are orderd and have a definite count
can have duplicate values
Unlike Sets, list doesnot need a built-in function for creation of list.
Unlike Sets, list may contain mutable elements.
Lists are a useful tool for preserving a sequence of data and further iterating over it.
Tuples can also be added to a list
while lsit can be added to a lsit
->THREE METHODS ARE USED FOR ADDITION IN LIST
1.Appened
2.insert
3.extend
while for removing 
1.remove
2.pop
"""

# list= [1,'a', 'asad',0.1]
# print(list)
# print(list[0])
# list.append(2) #adds at the end postion
# list.append((2,3,4,)) #adds a list to a tuple
# list.append(["asad", "r"]) #adds a list in a list
# print(list)
# list.insert(3,"ali") # 3 defines position( must to insert )
# print(list)
# list.extend([3,4,6,"Rajput"]) #adds multiple values at the same time at end of list
# print(list)
# list.remove(1) #removes the 1st occurence of the element 1 in list use iterator to remove the more 
# print(list) 
# list.pop(0) #removes the 1st character but by default removes the last character 
# print(list)

# """while using the pop fuction and for to iter over a list then be mindfull 
# because what is 1 during the 1st round might be 0 at 2nd  """
# """IMPORTANT"""
# list =[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17] #prints the numbers from 0(1) to -6 position that starts from backward
# print(list[:-6])
# print(list[-6:-1])

"""tuples like lists can store different types of data but unlike they are immutable (tuple1=(1,2,3,4); tuple1[0]=100 (invalid)) 
and their processing is faster
lists consume more memory compared to tuples and are more error prone while have many in-built functions
Creation of Python tuple without the use of parentheses is known as Tuple Packing-> 1,2,3,4,5,6;
can contain any no: and type of data type
list operations are more error prone while of tuples are safe
the elements in tuple are accessed via unpacking or indexing (or even by attribute in the case of named tuples)
In unpacking of tuple number of variables on left hand side should be equal to number of values in a given tuple.
In concatenation of tuple the + operator is used and
Only same data structures can be combined with concatenation, an error arises if a list and a tuple are combined
Tuples are immutable and hence they do not allow deletion of a part of it. Entire tuple gets deleted by the use of del() method.
Printing of Tuple after deletion results to an Error.
"""
# tuple = (1,2,3,4,5,"asad",0.1,0.2);
# tuple1 = (1,); #the single value in tuple is given , at end to make it tuple
# tuple2=(tuple,tuple1);
# print(tuple2) #nested tuple
# print((tuple1)*4)
# n=3
# for i in range (n):
#     tuple1=(tuple1,);
#     print(tuple1)

# tuple=tuple("python"); # this converts the string into tuple
# print(tuple[2])

# tuple1= (1,3,4); #this assigns different values of tuple to different variables
# a,b,c=tuple1 
# print(a,b,c)


"""DICTIONARY 
A collection which is changeable and indexed.
behave like a data base
In Python dictionaries are written with curly brackets, and they have keys and values
it is built in in python. it used to hold data that are related
While the values can be of any data type and can repeat, keys must 
be of immutable type (string, number or tuple with immutable elements) and must be unique
there are 2 methods for accessing values by using the key
1. my_dict["key"]( this gives the key error if the value is not found)
2. my_dict.get("key")( gives none if the value is not found)
3. my_dict.keys() (gives all the keys in the dict)
4. my_dict.values()( gives all the values in the dict)
5. my_dict.items()( gives all the keys and values( in tuple pairs))
--> In dict the values and keys can be added and removed while if the key value already exisits then the value gets updated and
update() method can be used to update the key
del operation can be used to delete a value or a whole dict or values from nested dict
"""

# dict={
#     "name":"Asad",
#     "Id":"04282513008"
# }
# print(dict)
# print(dict["name"])
# print(dict.get("Id"))
# print(dict.keys())
# print(dict.values())
# print(dict.items()) #The returned format of this is a list made up of (key, value) tuple pairs with the dict_items view object

# sammy = {'username': 'sammy-shark', 'online': True, 'followers': 987}
# jesse = {'username': 'JOctopus', 'online': False, 'points': 723}

# for common_key in sammy.keys() & jesse.keys(): #loop that iters over to look for common keys
#     print(sammy[common_key], jesse[common_key]) #prints the values of common keys


# for keys, values in sammy.items():
#     print(keys,"----",values)

# dict={}
# dict["name"]="Asad Ali" #adds the items to a dict
# print(dict)
# dict["set_of_values"] = 1,2,3,4,5 #Adds a set of values to a single key
# print(dict)
# dict["name"]="Ahmed Faraz" #updates a value
# print(dict)
# dict["name"] ={"nested":{1:2,2:3}}
# print(dict)
# dict["id"] = 9873
# dict["Followers"] = 129873
# dict["cnic"] = 4354649873
# print(dict)
# del(dict["cnic"]) #removes all values and keys
# del(dict["name"]["nested"])
# removed=dict.pop("id") #removes the item from dict and return the value
# print(removed)
# remove=dict.popitem() #takes no argument and removes any arbitrary item and return it
# print(remove)
# print(dict)
# dict.clear() #clears out all the items from a list and makes it empty
# print(dict)

"""STACKS (LIFO or FILO)
is a linear collection of items (books in a box in and out from same position)
in this random access is not allowed as we can do in lists or arrays
helps to retrieve and store data sequentially
takes O(1) time for insertion and deletion
"""
"""the below ones are lists and work as stacks the list stacks and deque stacks both uses append and pop fuctions
deque gives O(1) time complexity while O(n) is of lists
"""
# stacks=[]
# stacks.append('a')
# stacks.append('b')
# stacks.append('c') #adds elements to the last 
# print(stacks)
# print(stacks.pop()) #removes elements form the last
# print(type(stacks))

#from deque
# from collections import deque
# stacks=deque()
# stacks.append("a")
# stacks.append("b")
# stacks.append("c")
# stacks.append("d")
# print(stacks)
# print(type(stacks))
# print(stacks.pop())
# print(stacks.pop())

# from queue import LifoQueue
# stack=LifoQueue(maxsize=3) #if maxsize=0 then default and stack.full() can never be true
# stack.put("a")
# stack.put("b")
# stack.put("c")
# print(stack.qsize())
# print("full: ",stack.full()) #gives true if the stack is full
# print(stack.get()) #gives the element in lifo order
# print(stack.get())
# print(stack.qsize())
# print(stack.get())
# print("Empty: ",stack.empty())


"""QUEUE (FIFO) open on both sides
is a linear data structure
enqueue: Adds an element to the end of the queue (if queue is full then it is said to be overflow condition) (have O(n)complexity)
dequeue: Removes an element from the start of the queue (if queue is empty then it is said to be underflow condition) (have O(n)complexity)
duplication is allowed in it
they are slow compared to those stacks
lists can also be used as queues and instead of enqueue and dequeue append() and pop() are used but they are slow compared to those 
and take O(n) time
queue can also be implemened by using deque class from collections module 
deque is given priority inplace of list because it is quicker O(1) than of list O(n) 
queue is built-in module of python
"""

# import queue
# L=queue.Queue(maxsize=4)
# print(L.qsize())
# L.put("a")
# L.put("b")
# L.put("c")
# L.put("d")
# print(L.full())
# print(L.qsize())
# print(L.get()) #gives a 
# print(L.get())
# print(L.get())
# print(L.get())
# print(L.empty())

# queue=[]
# queue.append("a")
# queue.append("b")
# queue.append("c")
# queue.append("d")
# queue.append("e")

# print(queue)
# print(queue.pop(0))
# print(queue.pop(0))
# print(queue.pop(0))
# print(queue.pop(0))

# from collections import deque
# q = deque()
# q.append("A")
# q.append("B")
# q.append("C")
# q.append("D")
# print(q)
# print(q.popleft())
# print(q.popleft())
# print(q.popleft())
# print(q.popleft())

# vowels =0
# str = input("enter the string")
# for i in range (len(str)):
#     if (str[i]=='a') or (str[i]=='e') or (str[i]=='i') or (str[i]=='o') or (str[i]=='u'):
#         vowels+=1
# print(vowels)

"""DONE BRO"""


"""FINALS PREPARATION"""


# class car:
#     model ="BMW"
#     year = 2020
#     color = "black"
# print(car.model,car.color)

"""
car is class and mycar is object model, year and color are attributes of the class car
The __init__() method is automatically called when you create an object.
It is commonly used to initialize the object's attributes.
=> __init__() =>Initializes an object
=> self	=>Refers to the current object and allows each object to maintain its own data
A method is a function defined inside a class.

"""

"""CLASSES AND OBJECTS"""
# class car:
#     def __init__(self,model,year,color):
#         self.model = model
#         self.year = year
#         self.color = color
# mycar=car("BMW",2020,"BLACK")
# adees_car =car("lamborghini",2022,"Black")
# print(mycar.model,adees_car.model)

# class Student:
#     def __init__(self, name):
#         self.name = name
#     def introduce(self):
#         print("My name is", self.name)
# student1 = Student("Ali")
# student1.introduce()

"""LINKED LISTS
"""


# Node class
# class Node:
#     # Creates a node containing data and a pointer to the next node
#     def __init__(self, data):
#         self.data = data
#         self.next = None


# # LinkedList class
# class LinkedList:
#     # Initially, head=None means the linked list is empty
#     def __init__(self):
#         self.head = None

#     # Function to print the linked list
#     def printList(self):
#         temp = self.head
#         while temp:
#             print(temp.data)
#             temp = temp.next


# # Creating an object of LinkedList class
# llist = LinkedList()

# # Creating three nodes
# llist.head = Node(1)
# second = Node(2)
# third = Node(3)

# # Connecting the nodes
# llist.head.next = second
# second.next = third

# # Printing the linked list
# llist.printList()


"""Single linked list"""

# class Node:
    
#     def __init__(self, data):
#         self.data =data
#         self.next = None
        
# class linkedlist:
    
#     def __init__(self):
#         self.head = None
    
#     def print_list(self):
#         temp =self.head
#         while temp:
#             print(temp.data)
#             temp = temp.next
    
#     def push_node(self, new_data):
#         new_node= Node(new_data)
#         new_node.next =self.head
#         self.head = new_node
    
#     def append(self, new_data):
#         new_node = Node(new_data)
#         if self.head is None:
#             self.head = new_node
#         else:
#             current = self.head
#             while current.next:
#                 current = current.next
#             current.next = new_node
    
#     def insert_after(self, prev_node, new_data):
#         if prev_node is None:
#             print("The given previous node must be in linked list.")
#             return
#         new_node = Node(new_data)
#         new_node.next = prev_node.next
#         prev_node.next = new_node
    
#     def size(self):
#         count = 0
#         current = self.head
#         while current:
#             count += 1
#             current = current.next
#         print("Size of linked list is: ", count)
    
#     def search(self, data):
#         count = 0
#         current = self.head
#         while current:
#             if current.data == data:
#                 return(current.data,"is found")
#             else:
#                 current= current.next
#         return(data,"not found")
    
#     def delete_node(self, key):
#         current = self.head
#     # If the head node must be deleted
#         if current is not None and current.data == key:
#             self.head = current.next
#             return
#     # Find the node before the one to delete
#         prev = None
#         while current is not None and current.data != key:
#             prev = current
#             current = current.next
#     # Key was not found
#         if current is None:
#             print("Value not found")
#             return
#     # Skip the node being deleted
#         prev.next = current.next 
    
#     def delete_at_position(self, position):
#         if self.head is None:
#             return
#         # Delete the first node
#         if position == 0:
#             self.head = self.head.next
#             return
#         current = self.head
#         # Stop at the node before the one to delete
#         for i in range(position - 1):
#             if current is None or current.next is None:
#                 print("Invalid position")
#                 return
#             current = current.next
#         # Remove the node at `position`
#         if current.next is None:
#             print("Invalid position")
#             return
#         current.next = current.next.next         


# llist = linkedlist()
# first = Node(0)
# second = Node(3)
# third = Node(4)

# llist.head = first
# first.next = second
# second.next = third

# llist.append(5)
# llist.print_list()
# llist.push_node(-1)
# llist.print_list()
# llist.insert_after(second, 3)
# llist.print_list()
# llist.insert_after(llist.head.next, 1)
# llist.print_list()
# llist.insert_after(llist.head.next.next, 2)
# # print(llist.head) #gives the address of the head node
# # print(llist.head.data) #gives the data of the head node
# llist.print_list()
# llist.delete_node(5)
# llist.print_list()
# llist.delete_at_position(2)
# llist.print_list() #gives whole list
# llist.size()
# print(llist.search(9))


"""DOUBLY LINKED LISTS"""
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next =None
#         self.prev =None

# class Doubly_Linked_List:
#     def __init__(self):
#         self.head = None

# dll = Doubly_Linked_List()
# first = Node(1)
# second = Node(2)
# third = Node(3)
# dll.head = first

# first.next = second
# second.prev = first
# second.next = third
# third.prev = second

# print(dll.head.data)
# print(dll.head.prev)
# print(dll.head.next.prev.data)



"""circular_linked_list"""
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next =None
# class Circular_Linked_List:
#     def __init__(self):
#         self.head = None

# cll =Circular_Linked_List()
# first = Node(2)
# second = Node(3)
# third = Node(4)
# fourth = Node(5)
# cll.head = first
# first.next = second
# second.next = third
# third.next = fourth
# fourth.next = first 
# print(cll.head.data)


"""
FINALS PREPARATION
"""
"""Linked lists"""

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


"""SEARCHING AND SORTING ALGORITHMS
"""
"""
1. Comparison table
Search algorithm|| Best case||Average case||Worst case
Linear Search||O(1)||O(n)||O(n)
Binary Search||O(1)||O(log n)||O(log n)
"""

"""• Root is the topmost node of the tree
• Edge is the link between two nodes
• Child is a node that has a parent node
• Parent is a node that has an edge to a child node
• Leaf is a node that does not have a child node in the tree
• Height is the length of the longest path to a leaf
• Depth is the length of the path to its root"""


"""TREES"""

# class tree:
#     def __init__(self,data):
#         self.data=data
#         self.left=None
#         self.right= None
# root = tree(0)
# root.left = tree(1)
# root.right= tree(2)
# print(root.data)
# print(root.left.data)
# print(root.right.data)


# from queue import Queue
# class tree:
#     def __init__(self, data):
#         self.data = data
#         self.left= None
#         self.right=None

#     def addLEFT(self,newdata):
#         if self.left is None:
#             self.left = tree(newdata)
#         else:
#             newnode= tree(newdata)
#             newnode.left = self.left
#             self.left = newnode
    
#     def preorder(self):
#         print(self.data)
#         if self.left:
#             self.left.preorder()
#         if self.right:
#             self.right.preorder()
#     def inorder(self):
#         if self.left:
#             self.left.inorder()
#         print(self.data)
#         if self.right:
#             self.right.inorder()
#     def postorder(self):
#         if self.left:
#             self.left.postorder()
#         if self.right:
#             self.right.postorder()
#         print(self.data)
#     def bfs(self):
#         queue = Queue()
#         queue.put(self)
#         while not queue.empty():
#             currentnode = queue.get()
#             print(currentnode.data)
#             if currentnode.left:
#                 queue.put(currentnode.left)
#             if currentnode.right:
#                 queue.put(currentnode.right)

#     def addRIGHT(self, newdata):
#         if self.right is None:
#             self.right = tree(newdata)
#         else:
#             newnode = tree(newdata)
#             newnode.right = self.right
#             self.right = newnode

# root= tree(0)
# root.addLEFT(1)
# root.addRIGHT(4)
# root.addLEFT(2)
# # print(root.left.data)
# # print(root.left.left.data)
# tree.preorder(root)
# print("============")
# tree.inorder(root)
# print("============")
# tree.postorder(root)
# print("============")
# tree.bfs(root)


# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None
#         self.right = None

# class BinaryTree:
#     def __init__(self):
#         self.root = None
#     # Insert nodes level by level
#     def insert(self, data):
#         new_node = Node(data)
#         if self.root is None:
#             self.root = new_node
#             return
#         queue = [self.root]
#         while queue:
#             current = queue.pop(0)
#             if current.left is None:
#                 current.left = new_node
#                 return
#             else:
#                 queue.append(current.left)

#             if current.right is None:
#                 current.right = new_node
#                 return
#             else:
#                 queue.append(current.right)

#     # Display tree in level order
#     def display(self):
#         if self.root is None:
#             print("Tree is empty")
#             return
#         queue = [self.root]
#         while queue:
#             current = queue.pop(0)
#             print(current.data, end=" ")
#             if current.left:
#                 queue.append(current.left)
#             if current.right:
#                 queue.append(current.right)
#         print()

#     # Delete a node from normal Binary Tree
#     def delete(self, value):
#         if self.root is None:
#             print("Tree is empty")
#             return
#         queue = [self.root]
#         target = None
#         deepest = None
#         parent = None
#         while queue:
#             current = queue.pop(0)
#             if current.data == value:
#                 target = current
#             if current.left:
#                 parent = current
#                 deepest = current.left
#                 queue.append(current.left)
#             if current.right:
#                 parent = current
#                 deepest = current.right
#                 queue.append(current.right)
#         if target is None:
#             print("Value not found")
#             return
#         # If only root exists
#         if deepest is None:
#             self.root = None
#             return
#         # Replace target data with deepest node data
#         target.data = deepest.data
#         # Delete deepest node from its original position
#         if parent.right == deepest:
#             parent.right = None
#         else:
#             parent.left = None

# # Main program
# tree = BinaryTree()
# tree.insert(10)
# tree.insert(20)
# tree.insert(30)
# tree.insert(40)
# tree.insert(50)
# tree.insert(60)
# print("Before deletion:")
# tree.display()
# tree.delete(20)
# print("After deletion:")
# tree.display()

"""past papers question"""
# class Node:
#     def __init__(self,data):
#         self.data= data
#         self.next = None
#         self.prev = None
# class Dlinkedl:
#     def __init__(self):
#         self.head= None
#         self.tail=None
#     def printlist(self):
#         if self.head is None:
#             print("list is empty")
#             return
#         current = self.head
#         while current:
#             print(current.data)
#             current=current.next
#     def push(self, newdata):
#         newnode = Node(newdata)
#         if self.head is None:
#             self.head = newnode
#             self.tail = newnode
#             return
#         self.head.prev = newnode
#         newnode.next = self.head
#         self.head = newnode
#     def append(self,newdata):
#         newnode = Node(newdata)
#         if self.head is None:
#             self.head = newnode
#             self.tail = newnode
#             return
#         self.tail.next= newnode
       
#         newnode.prev = self.tail
#         self.tail=newnode 
#     def insert(self, newdata, current):
#         if current is None:
#             print("no such node exists")
#             return
#         newnode= Node(newdata)
#         if self.head is None:
#             self.head= newnode
#             self.tail=newnode
#             return
#         if current.prev is None:
#             newnode.next = self.head
#             self.head.prev= newnode
#             self.head=newnode
#             return
#         if current.next is None:
#             self.tail.next= newnode
#             newnode.prev = self.tail
#             self.tail= newnode
#             return
#         current.next.prev=newnode
#         newnode.prev=current
#         newnode.next=current.next
#         current.next=newnode
            
        
#     def delete(self,node):
#         if self.head is None:
#             print("the list is empty")
#             return
#         if node == self.head and node == self.tail:
#             self.head = None
#             self.tail=None
#             return
#         if node is None:
#             print("no such node exists")
#             return
#         if node.prev is None:
#             self.head=self.head.next
#             self.head.prev=None
#             return
#         if node.next is None:
#             self.tail=self.tail.prev
#             self.tail.next=None
#             return
#         node.prev.next=node.next
#         node.next.prev=node.prev




# dll=Dlinkedl()

# dll.push(19)
# dll.push(2)
# dll.push(35)
# dll.push(91)
# dll.push(43)
# dll.push(16)
# dll.push(24)
# dll.push(7)
# dll.push(80)
# dll.append(72)
# dll.printlist()


# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
# class LinkedList:
#     def __init__(self):
#         self.head = None
#         self.tail = None
#     # Traversal
#     def printlist(self):
#         current = self.head

#         if current is None:
#             print("List is empty")
#             return
#         while current:
#             print(current.data, end=" -> ")
#             current = current.next
#         print("None")
#     # Insert at beginning
#     def push(self, newdata):
#         newnode = Node(newdata)
#         if self.head is None:
#             self.head = newnode
#             self.tail = newnode
#             return
#         newnode.next = self.head
#         self.head = newnode
#     # Insert at end
#     def append(self, newdata):
#         newnode = Node(newdata)
#         if self.head is None:
#             self.head = newnode
#             self.tail = newnode
#             return
#         self.tail.next = newnode
#         self.tail = newnode
#     # Insert after a given node
#     def insert(self, newdata, current):
#         if current is None:
#             print("Node does not exist")
#             return
#         newnode = Node(newdata)
#         newnode.next = current.next
#         current.next = newnode
#         if current == self.tail:
#             self.tail = newnode
#     # Delete a node by value
#     def delete(self, key):
#         if self.head is None:
#             print("List is empty")
#             return
#         current = self.head
#         previous = None
#         while current and current.data != key:
#             previous = current
#             current = current.next
#         if current is None:
#             print("Node does not exist")
#             return
#         if previous is None:
#             self.head = current.next
#         else:
#             previous.next = current.next
#         if current == self.tail:
#             self.tail = previous
#         if self.head is None:
#             self.tail = None

# # Creating linked list
# ll = LinkedList()
# ll.push(36)
# ll.push(18)
# ll.push(52)
# ll.push(2)
# ll.push(73)
# ll.printlist()
# ll.delete(18)
# ll.printlist()
# ll.insert(30,ll.head.next.next)
# ll.printlist()

# def binarysearch(targrt, arr):
#     low = 0
#     high = len(arr)-1
#     while low <=high:
#         mid = (low+high)//2
#         if arr[mid]==targrt:
#             return mid
#         elif targrt<arr[mid]:
#             high= mid-1
#         else:
#             low = mid+1
#     return -1

"""selection sort"""
# arr = [5, 3, 8, 2, 1]
# n = len(arr)
# for i in range(n-1):
#     min_index = i
#     for j in range(i+1, n):
#         if arr[j] < arr[min_index]:
#             min_index = j
#     arr[i], arr[min_index] = arr[min_index], arr[i]
# print(arr)

"""insertion sort"""
# arr = [5, 3, 8, 2, 1]
# n = len(arr)
# for i in range(1, n):
#     key = arr[i]
#     j = i - 1
#     while j >= 0 and arr[j] > key:
#         arr[j+1] = arr[j]
#         j = j - 1
#     arr[j+1] = key
# print(arr)
