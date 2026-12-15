#Author: Nur Majid
#Date: 2026-05-30
#Description: This module defines the DSAStack class, which implements a stack data structure using an array. The DSAStack supports operations such as pushing new values onto the stack, popping values from the top of the stack, peeking at the top value without removing it, and checking if the stack is empty or full. The stack uses a simple array-based implementation where the top of the stack corresponds to the end of the array. The DSAStack is used by the Dispatcher for managing function calls and other scenarios where a last-in-first-out (LIFO) data structure is appropriate.

#Ref. class DSAStack is from practical 3.


"""DSAStack
-> data fields:
    PRIVATE [ stack: array of Object, count: int ]
-> methods:
    PUBLIC [ push(value): void, pop(): Object, peekStack():  Object, isEmpty: bool, getCount(): int ]

    => top of stack = back of array
    => top is at stack[count - 1] """


#Import DSALinkedList class
import numpy as np

class DSAStack:

    def __init__(self, maxCapacity=100):
        self._stack = np.empty(maxCapacity, dtype=object)
        self._maxCapacity = maxCapacity
        self._count = 0

    def getCount(self):
        return self._count
    
    def isEmpty(self):
        return self._count == 0
    
    def isFull(self):
        return self._count == self._maxCapacity
    

    """
    - check if stack is full, if so raise exception
    - else:
        -> insert the value at the top of stack
        -> increment count
    """
    def push(self, item):
        if self._isFull():
            raise Exception("Stack is full")
        self._stack[self._count] = item
        self._count += 1


    def peekStack(self):
        if self._isEmpty():
            raise Exception("Stack is Empty")
        return self._stack[self._count - 1]
    
    
    #reuse peekStack() feauture
    def pop(self):
        poppedValue = self.peekStack()  
        self._count -= 1
        self._stack[self._count] = None

        return poppedValue
