#Author: Nur Majid
#Date: 2026-05-30
#Description: This module defines the DSALinkedList class, which implements a doubly linked list data structure to manage a collection of nodes. The DSALinkedList class provides methods for inserting nodes at the beginning or end of the list, removing nodes from the beginning or end, peeking at the first or last node, checking if the list is empty, getting the count of nodes, and displaying the contents of the list. The list is used by the Dispatcher to manage pickup requests and other dynamic data structures.

#ref.: from week 4 Lab


"""
--> DSAListNode
    -> data fields:
        PUBLIC [ value: Object, next: DSAListNode, prev: DSAListNode]

--> DSALinkedList
    -> data fields:
        PRIVATE [ head: DSAListNode, tail: DSAListNode, count: int ]
    -> methods:
        PUBLIC [ insertFirst(value): void, insertLast(value): void, removeFirst(): Object, removeLast(): Object, peekFirst(): Object, peekLast(): Object, getCount(): int, isEmpty(): bool, remove(value): Object, displayList(): void ]
"""



class _DoublyNode:
    #Constructor
    def __init__(self, Value):
        self.value = Value
        self.next = None 
        self.prev = None



#Doubly Linked List with head and tail pointer (double-ended)
class DSALinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0


    def isEmpty(self):
        return self.count == 0
    
    def getCount(self):
        return self.count
    
    
    def insertFirst(self, value):

        newNode = _DoublyNode(value)

        if self.isEmpty():
            self.tail = newNode
        else:
            self.head.prev = newNode
            newNode.next = self.head

        self.head = newNode
        self.count += 1


    def insertLast(self, value):

        newNode = _DoublyNode(value)

        if self.isEmpty():
            self.head = newNode
        else:
            self.tail.next = newNode
            newNode.prev = self.tail
        
        self.tail = newNode
        self.count += 1


    #REMOVE METHODS
    def removeFirst(self):
        if self.isEmpty():
            raise Exception("List is Empty")
        
        nodeToRemove = self.head
        
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = nodeToRemove.next
            self.head.prev = None
        
        nodeToRemove.next = None
        nodeToRemove.prev = None
        self.count -= 1

        return nodeToRemove.value


    def removeLast(self):
        if self.isEmpty():
            raise Exception("List is Empty")
        
        nodeToRemove = self.tail

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = nodeToRemove.prev
            self.tail.next = None
        
        nodeToRemove.next = None
        nodeToRemove.prev = None
        self.count -= 1

        return nodeToRemove.value 


    
    def remove(self, value):

        currentNode = self.head
        found = False
        nodeToRemove = None

        while currentNode != None and not found:
            if currentNode.value == value:
                found = True
                # Case 1: only node in list
                if self.head == self.tail:
                    self.head = None
                    self.tail = None

                # Case 2: removing the head
                elif currentNode == self.head:
                    self.head = currentNode.next
                    self.head.prev = None

                # Case 3: removing the tail
                elif currentNode == self.tail:
                    self.tail = currentNode.prev
                    self.tail.next = None

                # Case 4: removing a middle node
                else:
                    currentNode.prev.next = currentNode.next
                    currentNode.next.prev = currentNode.prev

                nodeToRemove = currentNode.value
                currentNode.next = None
                currentNode.prev = None
                self.count -= 1

            else:
                currentNode = currentNode.next
        
        if not found:
            raise Exception("Value not found in list")
        
        return nodeToRemove
    

    def peekFirst(self):
        if self.isEmpty():
            raise Exception("List is Empty")

        return self.head.value
        

    def peekLast(self):
        if self.isEmpty():
            raise Exception("List is Empty")
        
        return self.tail.value
        

    #method to display the contents of the list 
    def displayList(self):
        current = self.head
        while current != None:
            print(current.value)
            current = current.next



    #dunder methods for iteration and string representation
    def __iter__(self):
        self._iterNode = self.head
        return self
    
    def __next__(self):
        if self._iterNode is None:
            raise StopIteration
        else:
            value = self._iterNode.value
            self._iterNode = self._iterNode.next
            return value

    