#Author: Nur Majid
#Date: 2026-05-30
#Description: This module defines the DSAQueue class, which implements a circular queue data structure using an array. The DSAQueue supports operations such as enqueueing new values, dequeueing values from the front of the queue, peeking at the front value without removing it, and checking if the queue is empty or full. The queue uses wrap-around logic to efficiently utilize the array space, allowing for a fixed maximum capacity. The DSAQueue is used by the Dispatcher to manage incoming pickup requests in a first-in-first-out (FIFO) manner.


#Ref. class DSAQueue is from practical 3. 


"""DSAQueue
-> data fields:
    PRIVATE [ queue: array of Object, count: int, front: int, rear: int ]
-> methods:
    PUBLIC [ enqueue(value): void, dequeue(): Object, peek(): Object, isEmpty(): bool, isFull(): bool, getCount(): int]

    => rear  = (rear + 1) % queue.length
    => front = (front + 1) % queue.length
"""

import numpy as np


class DSAQueue:

    #default capacity is 100
    def __init__(self, maxCapacity=100):
        self._queue = np.empty(maxCapacity, dtype=object)
        self._maxCapacity = maxCapacity
        self._count = 0
        self._front = 0
        self._rear = -1

    
    def getCount(self):
        return self._count
    
    def isEmpty(self):
        return self._count == 0
    
    def isFull(self):
        return self._count == self._maxCapacity
    

    """
    - check if queue is full, if so raise exception
    - else:
        -> calculate rear index using wrap-around
        -> enqueue the value at rear index
        -> increment count
    """

    def enqueue(self, value):
        if self.isFull():
            raise Exception("Queue is Full")
        self._rear = (self._rear + 1) % self._maxCapacity
        self._queue[self._rear] = value
        self._count += 1
        

    """
    - check if queue is empty, if so raise exception
    - else:
        -> remove the value at front index
        -> set the value at front index to None 
        -> calculate new front index using wrap-around
        -> decrement count
    """
    def dequeue(self):
        if self._count == 0:
            raise Exception("Queue is Empty")

        removeValue = self._queue[self._front]
        self._queue[self._front] = None
        self._front = (self._front + 1) % self._maxCapacity
        self._count -= 1

        return removeValue


    def peekQueue(self):
        if self.isEmpty():
            raise Exception("Queue is Empty")
        
        return self._queue[self._front]
    