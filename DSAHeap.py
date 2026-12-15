#Author: Nur Majid
#Date: 2026-05-30
#Description: This module defines the DSAHeap class, which implements a max-heap data structure to manage pickup requests based on their priority. Each entry in the heap consists of a priority value and an associated object (such as a pickup request). The DSAHeap class provides methods for adding new entries, removing the highest-priority entry, peeking at the top entry, displaying the contents of the heap, and performing an in-place heap sort. The heap is used by the Dispatcher to ensure that pickup requests are processed in the correct order of priority.


#Ref.: From week 8 Lab

import numpy as np


"""TODO:
DSAHeapEntry class:
    - priority: int
    - value: Object
    + getPriority(): int
    + setPriority(priority): void
    + getValue(): Object
    + setValue(value): void
"""
#heap Entry class
class DSAHeapEntry:
    def __init__(self, priority, value):
        self._priority = priority
        self._value = value
 
    def getPriority(self):
        return self._priority
 
    def setPriority(self, priority):
        self._priority = priority
 
    def getValue(self):
        return self._value
 
    def setValue(self, value):
        self._value = value



"""TODO
DSAHeap class:
    - heap: DSAHeapEntry[]
    - count: int
    + add(priority, value): void
    + remove(): DSAHeapEntry
    + display(): void
    - trickleUp(index): void
    - trickleDown(index): void
"""
#Max-heap class
class DSAHeap:
    
    #Constructor
    def __init__(self, maxSize=100):
        self._heap = np.empty(maxSize, dtype=object)
        self._maxSize = maxSize
        self._count = 0
 

    #methods

    """
    add():
     - insert (priority, value) at end of used portion of heap array
     - then trickle up
    """
    def add(self, priority, value):
        #check if full
        if self._count >= self._maxSize:
            raise Exception("Heap is full") 

        insertIdx = self._count
        self._heap[insertIdx] = DSAHeapEntry(priority, value)
        self._count += 1
        self._trickleUp(insertIdx)


    """
    remove():
    - copy root
    - move last item to root
    - decrement count
    - then trickle down
    """
    def remove(self):
        #check if empty
        if self._count == 0:
            raise Exception("Heap is empty")
        
        root = self._heap[0]

        lastItemIdx = self._count - 1
        
        self._heap[0] = self._heap[lastItemIdx]
        self._heap[lastItemIdx] = None
        self._count -= 1

        self._trickleDown(self._heap, 0, self._count)

        return root
    

    #peek at root
    def peek(self):
        if self._count == 0:
            raise Exception("Heap is empty")
        
        return self._heap[0]


    #display: node(priority, value)
    def display(self):
        ii = 0
        while ii < self._count:
            entry = self._heap[ii]
            print(f"[{ii}] Priority: {entry.getPriority()} Value: {entry.getValue()}")
            ii += 1


    """
    heapSort (in-place):
    - heapify imported array
        -> repeatedly swap root with last item in unsorted region 
        -> then trickle down root to restore heap property in unsorted region
    - imported array is an array of DSAHeapEntry
        -> sorts ascending by priority
    """
    def heapSort(self, array, numItems):

        self._heapify(array, numItems)

        ii = numItems - 1
        while ii >= 1:

            # swap array[0] with array[ii]
            temp = array[0]
            array[0] = array[ii]
            array[ii] = temp

            # restore heap property
            self._trickleDown(array, 0, ii)
            ii -= 1

    #healper
    def _heapify(self, array, numItems):

        #starting from leaf --> trickle down each node going backwards
        ii = (numItems // 2) - 1
        while ii >= 0:
            self._trickleDown(array, ii, numItems)
            ii -= 1
    

    """trickleUp:
    - while currNode != root AND currNode > parent:
     -> swap them and move up
    """
    def _trickleUp(self, curIdx):

        parentIdx = (curIdx - 1) // 2

        while curIdx > 0 and self._heap[curIdx].getPriority() > self._heap[parentIdx].getPriority():
            #swap child and parent
            temp = self._heap[parentIdx]
            self._heap[parentIdx] = self._heap[curIdx]
            self._heap[curIdx] = temp

            curIdx = parentIdx
            parentIdx = (curIdx - 1) // 2


    """trickleDown:
    - get the Idx of current item (curIdx)
    - while True:
        - get lChildIdx AND rChildIdx
        Check completeness of BT
        --> lChildIdx ==0 Then  => BREAK
        - Otherwise, pick the larger of the two children
        - Compare: If largerChild(priority) > current(priority) Then
            - swap largerChild and current
        - Repeat UNTIL Heap property is satisfied
    """
    def _trickleDown(self, array, curIdx, numItems):

        lChildIdx = (curIdx * 2) + 1
        rChildIdx = lChildIdx + 1
        keepGoing = True
        
        while keepGoing and lChildIdx < numItems:
            keepGoing = False
            largeIdx = lChildIdx

            if rChildIdx < numItems:
                if array[lChildIdx].getPriority() < array[rChildIdx].getPriority():
                    largeIdx = rChildIdx

            if array[largeIdx].getPriority() > array[curIdx].getPriority():

                temp = array[curIdx]
                array[curIdx] = array[largeIdx]
                array[largeIdx] = temp

                curIdx = largeIdx

                lChildIdx = (curIdx * 2) + 1
                rChildIdx = lChildIdx + 1
                keepGoing = True
