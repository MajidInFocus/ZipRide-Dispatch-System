#Author: Nur Majid
#Date: 2026-05-30
#Description: This module defines the DSAHashTable class, which implements a hash table data structure using open addressing with double hashing for collision resolution. The DSAHashTable supports operations such as inserting key-value pairs, retrieving values by key, checking for the existence of keys, and removing key-value pairs. The hash table automatically resizes itself to maintain an efficient load factor, ensuring that operations remain performant even as the number of items increases. The DSAHashTable is used by the Dispatcher to store and manage records of passengers and drivers efficiently.


#ref.: from week 8


import numpy as np
 
 
class DSAHashEntry:
    def __init__(self):
        self.key   = None
        self.value = None
        #0 = free, 1 = used, -1 = previously-used (aka tombstone)
        self.state = 0      
 
    def setKey(self, key):
        self.key = key
 
    def setValue(self, value):
        self.value = value
 
    def setState(self, state):
        self.state = state
 
    def getKey(self):
        return self.key
 
    def getValue(self):
        return self.value
 
    def getState(self):
        return self.state
 

 
class DSAHashTable:
    def __init__(self, dataSize=30):

        #optimal size based on load factor 0.7
        minSize = int(dataSize / 0.7)      
        self.size = self.findNextPrime(minSize)

        self.minSize = self.size
        self.hashArray = np.empty(self.size, dtype=object)
        self.numItems = 0
        self.deletedItem = 0
 
        # populate with empty entries
        for i in range(self.size):
            self.hashArray[i] = DSAHashEntry()

    #get capacity
    def capacity(self):
        return self.size
    
    #get number of items
    def items(self):
        return self.numItems
 
    """
    put(), hasKey(), get(), and remove() take the passed-in key and call hash()
    to convert it into an integer index. Keys are coerced to strings so the
    table accepts both string keys and integer IDs (e.g. PassengerID, DriverID).
    """
 
    #main hash: polynomial string hash, modulo table size
    def hash(self, key):

        #accept int IDs as well as strings
        key = str(key)

        hashValue = 0
        for char in key:
            hashValue = (31 * hashValue + ord(char))
        return hashValue % self.size
 

    #2ndhash for double hashing
    def secondHash(self, key):
        key = str(key)
        keyInt = 0
        for char in key:
            keyInt =  keyInt + ord(char)
        
        MAX_STEP = 7
        return MAX_STEP - (keyInt % MAX_STEP)
 
       
    def put(self, key, value):
        index = self.hash(key)
        firstDeleted = -1
        probeCount = 0
        step = self.secondHash(key)
 
        while self.hashArray[index].getState() != 0 and probeCount < self.size:
            if self.hashArray[index].getState() == 1:
                if self.hashArray[index].getKey() == key:
                    raise KeyError(f"Key '{key}' already exists.")
 
            elif self.hashArray[index].getState() == -1:
                if firstDeleted == -1:
                    firstDeleted = index
 
            index = (index + step) % self.size
            probeCount += 1
 
        #find insert location; reuse first tombstone if found 
        if firstDeleted != -1:
            insertAt = firstDeleted
            self.deletedItem -= 1
        else:
            insertAt = index
 
        self.hashArray[insertAt].setKey(key)
        self.hashArray[insertAt].setValue(value)
        self.hashArray[insertAt].setState(1)
        self.numItems += 1
 
        #grow when size exceeds LF 0.7 
        if ((self.numItems + self.deletedItem) / self.size) > 0.7:
            self.__resize(self.size * 2)
 
 
    def hasKey(self, key):
        index = self.hash(key)
        probeCount = 0
        step = self.secondHash(key)
 
        while self.hashArray[index].getState() != 0 and probeCount < self.size:
            if (self.hashArray[index].getState() == 1
                    and self.hashArray[index].getKey() == key):
                return True
            index = (index + step) % self.size
            probeCount += 1
 
        return False
 
    #
    def get(self, key):
        index = self.hash(key)
        probeCount = 0
        step = self.secondHash(key)
 
        while self.hashArray[index].getState() != 0 and probeCount < self.size:
            if (self.hashArray[index].getState() == 1
                    and self.hashArray[index].getKey() == key):
                return self.hashArray[index].getValue()
            index = (index + step) % self.size
            probeCount += 1
 
        raise KeyError(f"Key '{key}' not found.")
 

    #LoadFactor
    def getLoadFactor(self):
        return self.numItems / self.size
    
    
    #to find all values when need to walk through
    def getAllValues(self):
        values = np.empty(self.numItems, dtype=object)
        idx = 0
        for entry in self.hashArray:
            if entry.getState() == 1:
                values[idx] = entry.getValue()
                idx += 1
        return values
    
 
    def remove(self, key):
        index = self.hash(key)
        probeCount = 0
        step = self.secondHash(key)
 
        while self.hashArray[index].getState() != 0 and probeCount < self.size:
            if (self.hashArray[index].getState() == 1
                    and self.hashArray[index].getKey() == key):
                self.hashArray[index].setState(-1)
                self.numItems -= 1
                self.deletedItem += 1
 
                #shrink when load drops below 0.2
                if self.size > self.minSize and (self.numItems / self.size) < 0.2:
                    self.__resize(self.size // 2)
                return
            index = (index + step) % self.size
            probeCount += 1
 
        raise KeyError(f"Key '{key}' not found.")
 
 
    def findNextPrime(self, minSize):
        if minSize < 2:
            return 2
        elif minSize % 2 != 0:
            nextPrime = minSize
        else:
            nextPrime = minSize + 1
 
        while not self.__isPrime(nextPrime):
            nextPrime += 2
        return nextPrime
 
    def __isPrime(self, nextPrime):
        if nextPrime < 2:
            return False
        if nextPrime == 2:
            return True
        if nextPrime % 2 == 0:
            return False
        
        i = 3
        while (i * i) <= nextPrime:
            if nextPrime % i == 0:
                return False
            i += 2
        return True
 
 
    def __resize(self, newSize):
        oldArray = self.hashArray
 
        #avoid resizing below minSize 
        target = max(newSize, self.minSize)
        self.size = self.findNextPrime(target)
        self.hashArray = np.empty(self.size, dtype=object)
 
        for i in range(self.size):
            self.hashArray[i] = DSAHashEntry()
 
        #copy live items & reset counts
        liveCount = 0
        for entry in oldArray:
            if entry.getState() == 1:
                index = self.hash(entry.getKey())
                step = self.secondHash(entry.getKey())
                while self.hashArray[index].getState() == 1:
                    index = (index + step) % self.size
                self.hashArray[index].setKey(entry.getKey())
                self.hashArray[index].setValue(entry.getValue())
                self.hashArray[index].setState(1)
                liveCount += 1
 
        self.numItems = liveCount
        self.deletedItem = 0
