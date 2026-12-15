#Author: Nur Majid
#Date: 2026-05-30
#Description: This module serves as a test harness for analyzing the performance of sorting algorithms on pickup request data. It includes functions for generating random pickup requests based on a graph of locations, arranging the requests in different initial conditions (nearly sorted, randomly sorted, reverse sorted), and running sorting algorithms (merge sort and quicksort) while measuring the time taken, number of comparisons, and number of swaps. The test harness also provides an interactive menu for users to select the size of the dataset, the initial condition, the sorting algorithm, and the sorting key (priority or passenger ID). The results are displayed in a formatted manner, along with average performance metrics after multiple runs.




"""
-> generateRequests(n, graph)
   - Create n PickupRequest objects with random T values via Dijkstra's also 
   - pick random passengers/drivers from graph vertices
   - use a fixed random seed (42) to see the same data for each run ---> same outcome prediction
   - return array of Request objects
-> arrangeArray(array, condition)*
   *Use Ms. Ying harness code

-> Interactive menu:
    - let user choose size, condition, algorithm and sort by priority or ID
    - Display sorted Requests
    - Display average time taken, comparisons, swaps
      *discard first run
"""

import numpy as np
import random
import time

from pickUpRequest import PickupRequest as Request
from passenger import Passenger
from driver import Driver
import DSAsorts as Sorts

import testHarness_Graph 
from DSAGraph import DSAGraph as Graph


#CONTANTS
#repeat the tests 5 times; take average of last 4 runs
REPEATS = 5
DISCARD = 1

#conditions to test
NEARLY_SORTED = 0.10
RANDOM = 100

CONDITION_LIST = ["Nearly Sorted", "Randomly Sorted", "Reverse Sorted"]
ALGORITHM_LIST = ["Merge Sort", "Quick Sort"]

#for generating random passengers and drivers
NAMES = ["Harris", "Lee", "Kyaw", "Joshua", "Sidhard", "Ayat", "Jasmin", "Ying", "Joseph", "Marc", "Karl", "Leo", "Mallory", "Nina", "Raaj", "Peggy", "Choi", "Kim", "Sarah", "Tucci"]


#Data generation
def generateRequests(n, graph):

    #constant random seed
    random.seed(42)  

    requests = np.empty(n, dtype=object)


    #get all vertices from the graph
    vertices = np.empty(graph.getVertexCount(), dtype=object)
    currentVertex = graph.vertices.head
    vertex = 0
    while currentVertex != None:
        vertices[vertex] = currentVertex.value.getLabel()
        currentVertex = currentVertex.next
        vertex += 1
    numVertices = len(vertices)


    for i in range(n):
        passengerID = random.randint(1000, 1999)
        passengerName = NAMES[passengerID % len(NAMES)]
        passengerLocation = vertices[random.randint(0, numVertices - 1)]
        passengerMembershipTier = random.randint(1, 5)
        passenger = Passenger(passengerID, passengerName, passengerLocation, passengerMembershipTier)


        driverID = random.randint(3000, 3999)
        driverName = NAMES[driverID % len(NAMES)]
        driverLocation = vertices[random.randint(0, numVertices - 1)]
        driver = Driver(driverID, driverName, driverLocation, "Available")
        
        #get random T value using Dijkstra's algorithm
        graph.dijkstra(passengerLocation)
        driverVertex = graph.getVertex(driverLocation)
        T = driverVertex.getDistance()
        if T == 0:
            T= 0.5
        #unreacheable
        elif T == float('inf'):
            T = round(random.uniform(30, 60), 2)

        request = Request(passenger, driver, T)
        requests[i] = request

    return requests

#Arrange array based on conditions
def arrangeArray(array, condition):

    size = len(array)
    A = array.copy()

    if condition == "Nearly Sorted":
        swapCount = int(size * NEARLY_SORTED / 2 + 1)

        for ii in range(swapCount):
            idx1 = int(random.random() * size)
            idx2 = int(random.random() * size)

            temp = A[idx1]
            A[idx1] = A[idx2]
            A[idx2] = temp

    elif condition == "Randomly Sorted":
        for ii in range(size * RANDOM):
            idx1 = int(random.random() * size)
            idx2 = int(random.random() * size)

            temp = A[idx1]
            A[idx1] = A[idx2]
            A[idx2] = temp

    elif condition == "Reverse Sorted":
        for ii in range(size // 2):
            temp = A[ii]
            A[ii] = A[size - 1 - ii]
            A[size - 1 - ii] = temp

    return A


#Sort by priority
def sort(requests):
    A = requests.copy()
    Sorts.insertionSort(A)

    return A


def runSorts(array, algorithm):
    A = array.copy()

    if algorithm == "Merge Sort":
        counts = Sorts.mergeSort(A)
    elif algorithm == "Quick Sort":
        counts = Sorts.quickSortMedian3(A)

    return counts, A


def validateSorted(A):
    for i in range(len(A) - 1):
        if A[i]> A[i + 1]:
            raise ValueError("Array is not sorted ❌")
        

#set the sort key for the requests
def setSortKey(requests, key):
    for req in range(len(requests)):
        requests[req].setSortKey(key)


#print sorted requests
def printSortedRequests(sortedArray, SortBy):
    
    print(f"\nSorted by {SortBy}:\n")
    print(f"  {'Passenger🪪':<10} | {'Passenger Name':<20} | {'Tier':<5} | {'Driver Name':<20} | {'T⌛ (mins)':<10} | {'Priority':<10}")
    print("-" * 80)

    for req in range(len(sortedArray)):
        request = sortedArray[req]
        passenger = request.getPassenger()
        driver = request.getDriver()

        print(f"  {passenger.getPassengerID():<10} | {passenger.getName():<20} | {passenger.getMembershipTier():<5} | {driver.getName():<20} | {request._T:<10} | {request._priority:<10}")

    if SortBy == "T":
        print("\n   Sorted by: Estimated Pickup Time (⌛) in ascending order.")
    else:
        print("\n   Sorted by: Passenger 🪪 in ascending order.")  


#userInput
def getUserInput():

    print("=" * 80)
    print("         End-of-Day ANALYSIS         ")
    print("=" * 80)

    #fileName = input("Enter the path to the graph data file: ").strip()
    fileName= 'ZipRideRoadsTestData.csv'

    #Size choice
    print("Data size: \n 1. 100 requests\n 2. 500 requests\n 3. 1000 requests")
    sizeChoice = input("Enter choice (1-3): ").strip()
    if sizeChoice == "1":
        size = 100
    elif sizeChoice == "2":
        size = 500
    elif sizeChoice == "3":
        size = 1000
    else:
        print("Invalid choice.\nDefault size 100 requests.")
        size = 100

    #Alogirthm choice
    print("\nSorting Algorithm: \n 1. Merge Sort\n 2. Quick Sort")
    algoChoice = input("Enter choice (1-2): ").strip()
    if algoChoice == "1":
        algorithm = "Merge Sort"
    elif algoChoice == "2":
        algorithm = "Quick Sort"
    else:
        print("Invalid choice.\nDefault algorithm: Merge Sort.")
        algorithm = "Merge Sort"

    #Condition choice
    print("\nInitial Condition: \n 1. Nearly Sorted\n 2. Randomly Sorted\n 3. Reverse Sorted")
    conditionChoice = input("Enter choice (1-3): ").strip()
    if conditionChoice == "1":
        condition = "Nearly Sorted"
    elif conditionChoice == "2":
        condition = "Randomly Sorted"
    elif conditionChoice == "3":
        condition = "Reverse Sorted"
    else:
        print("Invalid choice.\nDefault condition: Randomly Sorted.")
        condition = "Reverse Sorted"

    #sor by choice
    print("\nSort Bookings with respect to: \n 1. Priority\n 2. Passenger ID")
    sortByChoice = input("Enter choice (1-2): ").strip()
    if sortByChoice == "1":
        sortBy = "T"
    elif sortByChoice == "2":
        sortBy = "passengerID"
    else:
        print("Invalid choice.\nDefault sort by: Priority.")
        sortBy = "T"

    return size, condition, algorithm, sortBy, fileName


#Run tests
def runTests(size, condition, algorithm, sortBy, filePath):

    graph = Graph()
    try:
        testHarness_Graph.loadGraphFromCSV(graph, filePath)
    except Exception as e:
        print(f"Error loading graph: {e}")
        return
    
    print(f"\n  Generating {size} requests...")
    requests = generateRequests(size, graph)

    #set sort
    setSortKey(requests, sortBy)

    originalSorted = sort(requests)

    displayArray = arrangeArray(originalSorted, condition)

    #run once to get the sorted result for display
    #to unpack tuple of (counts, sortedArray)--> use a placeholder for counts
    placeHolder, displaySorted = runSorts(displayArray, algorithm)

    #Check if the display sorted is correct
    validateSorted(displaySorted)

    print(f"\n   Algorithm: {algorithm}\n   Condition: {condition}\n   Size: {size}")
    if sortBy == "T":
        print("   Sort by: Priority")
    else:        
        print("   Sort by: Passenger ID")

    printSortedRequests(displaySorted, sortBy)


    #========Run timing tests=========
    totalTime = 0
    totalComparisons = 0
    totalSwaps = 0

    for i in range(REPEATS):
        testArray = arrangeArray(originalSorted, condition)

        startTime = time.time()
        counts, sortedArray = runSorts(testArray, algorithm)
        endTime = time.time()

        timeTaken = endTime - startTime

        validateSorted(sortedArray)

        if i >= DISCARD:
            totalTime += timeTaken
            totalComparisons += counts[0]
            totalSwaps += counts[1]

    numRuns = REPEATS - DISCARD
    avgTime = totalTime / numRuns
    avgComparisons = int(totalComparisons // numRuns)
    avgSwaps = int(totalSwaps // numRuns)

    print(f"\n   Average Time Taken: {avgTime:.6f} seconds")
    print(f"   Number of Comparisons: {avgComparisons}")
    print(f"   Number of Swaps: {avgSwaps}")
    print()


def main():

    flag = True
    while flag==True:
        size, condition, algorithm, sortBy, fileName = getUserInput()
        runTests(size, condition, algorithm, sortBy, fileName)

        cont = input("Run another test? (y/n): ").strip().lower()
        if cont != 'y':
            print("Exiting program.")
            flag = False

if __name__ == "__main__":
    main() 