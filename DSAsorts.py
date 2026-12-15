#Author: Nur Majid
#Date: 2026-05-30
#Description: sorting algorithms implemented in this module include bubble sort, insertion sort, selection sort, merge sort, and quicksort (with different pivot selection strategies). Each sorting function takes an array as input and sorts it in place. The merge sort and quicksort functions also include logic to count the number of comparisons and swaps made during the sorting process, which can be useful for analyzing the efficiency of the algorithms. These sorting methods can be used by the Dispatcher to organize data such as driver records or pickup requests based on various criteria.



#Ref.: from week1 and Week 9



# Data Structures and Algorithms COMP1002
#
# Python file to hold all sorting methods
#

import numpy as np
import random

def bubbleSort(A):

    size = len(A)

    sorted = False 
    sort_count = 0  

    while sorted==False: 

        sorted = True 
        
        for i in range(size-1 - sort_count):
            if A[i] > A[i+1]: 
                # swap elements
                temp = A[i]
                A[i] = A[i+1]
                A[i+1] = temp

                sorted = False 

        sort_count += 1 

    
        
def insertionSort(A):

    size = len(A)

    for i in range(1, size): 
        
        key = A[i]  
        j = i-1 

        while j >= 0 and A[j] > key:
            A[j+1] = A[j] 
            j -= 1

        A[j+1] = key 



def selectionSort(A):

    size = len(A)

    for i in range(size-1): 
        
        minIdx = i
        for j in range(i+1, size): 
            if A[j] < A[minIdx]: 
                minIdx = j 

        temp = A[i]
        A[i] = A[minIdx]
        A[minIdx] = temp


#Trace swap and comparison counts to show how many times each occurs during the sort.
"""
- create a count arry with 2 elements: counts[0] for comparisons, counts[1] for swaps
- pass and update the counts during sorting
- return the counts at the end of the sort 
"""
def mergeSort(A):
    countAndSwapCountsMerge = np.zeros(2, dtype=int)
    mergeSortRecurse(A, 0, len(A) - 1, countAndSwapCountsMerge)
    return countAndSwapCountsMerge


def mergeSortRecurse(A, leftIdx, rightIdx, counts):
    if leftIdx < rightIdx:

        midIdx = leftIdx + (rightIdx - leftIdx) // 2

        #left half
        mergeSortRecurse(A, leftIdx, midIdx, counts)

        #right half
        mergeSortRecurse(A, midIdx+1, rightIdx, counts)

        #merge sorted halves
        merge(A, leftIdx, midIdx, rightIdx, counts)


def merge(A, leftIdx, midIdx, rightIdx, counts):

    tempArr = np.empty( (rightIdx - leftIdx + 1), dtype=A.dtype )

    ii = leftIdx
    jj = midIdx + 1

    kk = 0 

    #merging while there are items in both sub-arrays
    while ii <= midIdx and jj <= rightIdx:
        #Increment comparison count
        counts[0] += 1
          
        if A[ii] <= A[jj]: 
            tempArr[kk] = A[ii] 
            ii += 1
        else:
            tempArr[kk] = A[jj] 
            jj += 1
            #Increment swap count
            counts[1] += 1

        kk += 1 

    #Copying remaining elements
    while ii <= midIdx:
        tempArr[kk] = A[ii]
        ii += 1
        kk += 1
        counts[1] += 1

    while jj <= rightIdx:
        tempArr[kk] = A[jj]
        jj += 1
        kk += 1
        counts[1] += 1

    #copying back to original array
    for k in range(leftIdx, (rightIdx+1)): 
        A[k] = tempArr[k-leftIdx]
        counts[1] += 1


#========Quick using leftmost element as pivot========

#Trace swap and comparison counts to show how many times each occurs during the sort.
def quickSort(A):
    countAndSwapCounts = np.zeros(2, dtype=int)
    quickSortRecurse(A, 0, len(A)-1, countAndSwapCounts)
    return countAndSwapCounts


def quickSortRecurse(A, leftIdx, rightIdx, counts):
    if leftIdx < rightIdx:

        pivotIdx = doPartitioning(A, leftIdx, rightIdx, leftIdx)

        #left half
        quickSortRecurse(A, leftIdx, pivotIdx - 1, counts)
        #right half
        quickSortRecurse(A, pivotIdx + 1, rightIdx, counts)


def doPartitioning(A, leftIdx, rightIdx, pivtIdx, counts):

    #move pivot to right-most position
    pivotValue = A[pivtIdx]

    #swap pivot the right-most position 
    A[pivtIdx] = A[rightIdx]
    A[rightIdx] = pivotValue
    counts[1] += 1  

    #move all values smaller than pivot to the left
    currIdx = leftIdx
    for ii in range(leftIdx, rightIdx):
        counts[0] += 1
        if A[ii] < pivotValue:
            temp = A[ii]
            A[ii] = A[currIdx]
            A[currIdx] = temp
            currIdx += 1
            counts[1] += 1

    #put pivot into its rightful place
    newPivotIdx = currIdx
    A[rightIdx] = A[newPivotIdx]
    A[newPivotIdx] = pivotValue
    counts[1] += 1

    return newPivotIdx
    


#========Quick using median of 3 pivot========
def quickSortMedian3(A):
    countAndSwapCountsQuick = np.zeros(2, dtype=int)
    quickSortMedian3Recurse(A, 0, len(A) - 1, countAndSwapCountsQuick)

    return countAndSwapCountsQuick


def quickSortMedian3Recurse(A, leftIdx, rightIdx, counts):

    if leftIdx < rightIdx:

        pivotIdx = medianOfThree(A, leftIdx, rightIdx, counts)
        newPivotIdx = doPartitioning(A, leftIdx, rightIdx, pivotIdx, counts)

        quickSortMedian3Recurse(A, leftIdx, newPivotIdx - 1, counts)
        quickSortMedian3Recurse(A, newPivotIdx + 1, rightIdx, counts)


def medianOfThree(A, leftIdx, rightIdx, counts):

    midIdx = (leftIdx + rightIdx) // 2

    a = A[leftIdx]
    b = A[midIdx]
    c = A[rightIdx]

    #increment comparison count for the two comparisons
    counts[0] += 2  


    if (a <= b <= c) or (c <= b <= a):
        #increment comparison count for the third comparison
        counts[0] += 1  
        return midIdx
    
    elif (b <= a <= c) or (c <= a <= b):
        counts[0] += 1
        return leftIdx
    
    else:
        counts[0] += 1
        return rightIdx



#========Quick using random pivot========
def quickSortRandom(A):
    quickSortRandomRecurse(A, 0, len(A) - 1)


def quickSortRandomRecurse(A, leftIdx, rightIdx):
    if leftIdx < rightIdx:

        pivotIdx = random.randint(leftIdx, rightIdx)

        newPivotIdx = doPartitioning(A, leftIdx, rightIdx, pivotIdx)

        quickSortRandomRecurse(A, leftIdx, newPivotIdx - 1)
        quickSortRandomRecurse(A, newPivotIdx + 1, rightIdx)



