#Author: Nur Majid
#Date: 2026-05-30
#Description: This module serves as a test harness for the Dispatcher class, allowing users to interact with the system through a command-line interface. The test harness provides a menu of options for requesting pickups, dispatching requests, updating membership tiers, displaying the heap state, showing available drivers, and viewing a summary of the system state. It also includes an automated demo mode that simulates a series of pickup requests and dispatches to demonstrate the functionality of the Dispatcher. The test harness loads initial data for the graph, passengers, and drivers from CSV files and uses the Dispatcher to manage the interactions between these components.


"""
Menu TODO:
    1. Set up environment:
        - load graph
        - load drivers
        - load passengers
    2. Create dispatcher instance
    3. Request pickups for passenger
    4. Dispatch next requests (Prioritised)
    5. Update membership tier for passenger
    6. Display Heap State
    7. Display Available Drivers
    8. Display Summary:
        - passenger
        - driver
        - heap counts
    9. Automate DEMO
    0. Exit
"""


import sys

#Loading through test harness
import testHarness_Graph
import testHarness_HashMap

from DSAGraph import DSAGraph as Graph
from DSAHashMap import DSAHashTable as HashMap
from DSAHeap import DSAHeap as Heap

from dispatcher import Dispatcher

import numpy as np


#Menu options
def displayMenu():
    print("="*50)
    print("\nDISPATCHER MENU")
    print("="*50)
    print(" 1. Request Pickup")
    print(" 2. Dispatch Next")
    print(" 3. Update Membership Tier")
    print(" 4. Display Heap State")
    print(" 5. Display Available Drivers")
    print(" 6. Display Summary")
    print(" 7. Automate DEMO")
    print(" 0. Exit")


#Helpers
def doSetup():

    graph = Graph()
    passengerTable = HashMap(25)
    driverTable = HashMap(25)
    heap = Heap(1000)

    #SETUP ENVIRONMENT
    try:
        testHarness_Graph.loadGraphFromCSV(graph, 'ZipRideRoadsTestData.csv')
    except Exception as e:
        print(f"   Failed to load graph: {e}")

    try:
        testHarness_HashMap.loadPassengers('passengerSampleData.csv', passengerTable)
    except Exception as e:
        print(f"   Failed to load passengers: {e}")

    try:
        testHarness_HashMap.loadDrivers('driverSampleData.csv', driverTable)
    except Exception as e:
        print(f"   Failed to load drivers: {e}")

    dispatcher =  Dispatcher(graph, passengerTable, driverTable, heap)

    return dispatcher


#request pickup for passenger by ID
def requestPickup(dispatcher):

    try:
        passengerID = int(input("Enter Passenger ID for pickup request: ").strip())
    except ValueError:
        print("Invalid Passenger ID.")
        return
    
    dispatcher.requestPickup(passengerID)


#dispatch next request in heap
def dispatchNext(dispatcher):
    dispatcher.dispatch()


#update membership tier for passenger by ID
def updateMembershipTier(dispatcher):
    try:
        passengerID = int(input("Enter Passenger ID to update membership tier: ").strip())
        newTier = int(input("Enter new membership tier (1-5): ").strip())
    except ValueError:
        print("Invalid inputs.")
        return

    dispatcher.updateMembershipTier(passengerID, newTier)


#display heap state
def displayHeapState(heap):

    size = heap._count
  
    if size == 0:
        print("Heap is empty.")
        return
    print("\n\t\tHEAP STATE\n")
    #print directly from the heap without rebuilding it, then restore the heap after printing
    print(f"    {'#':<5} | {'Priority':<10} | {'Passenger ID':<15} | {'Driver ID':<15} | {'T (mins)':<10}")
    print("-"*80)
    
    for i in range(size):
            entry = heap._heap[i]
            request = entry.getValue()
            passengerID = request.getPassenger()
            driverID = request.getDriver()

            print(f"    {i+1:<5} | {entry.getPriority():<10.2f} | {passengerID.getPassengerID():<15} | {driverID.getDriverID():<15} | {request.getT():<10}")


#display available drivers
def displayAvailableDrivers(driverTable):

    print("\n\t\tAVAILABLE DRIVERS\n")
    print(f"{'Driver ID':<10} | {'Name':<20} | {'Current Location':<20}")
    print("-"*50)

    counter = 0
    for entry in driverTable.hashArray:
        if entry.getState() == 1:
            driver = entry.getValue()
            if driver.getAvailabilityStatus() == "Available":
                print(f"{driver.getDriverID():<10} | {driver.getName():<20} | {driver.getCurrentLocation():<20}")
                counter += 1

    if counter == 0:
        print("No available drivers.")
    else:
        print(f"\nTotal available drivers: {counter}")


#display summary of system state
def displaySummary(graph, passengerTable, driverTable, heap):

    print("\n\t\tSYSTEM SUMMARY\n")
    print("-"*50)

    print(f"    Total Cities in graph:    {graph.getVertexCount()}")
    print(f"    Total Roads in graph:       {graph.getEdgeCount()}")
    print(f"    Total Passengers:           {passengerTable.numItems}")
    print(f"    Total Drivers:              {driverTable.numItems}")
    
    print("\n    Driver Stats:\n")

    #Driver Stats
    availableDrivers = 0
    busyDrivers = 0
    offlineDrivers = 0
    for entry in driverTable.hashArray:
        if entry.getState() == 1:
            driver = entry.getValue()
            status = driver.getAvailabilityStatus()
            if status == "Available":
                availableDrivers += 1
            elif status == "Busy":
                busyDrivers += 1
            elif status == "Offline":
                offlineDrivers += 1
    print(f"    Available Drivers:          {availableDrivers}")
    print(f"    Busy Drivers:               {busyDrivers}")
    print(f"    Offline Drivers:            {offlineDrivers}")
    print(f"    Pending requests in heap:   {heap._count}")


def automate(dispatcher, heap):
    print("\n\n\t\tDEMO\n")
    print("="*50)
    
    print("Enter 10 Passenger IDs to request pickups for (separated by spaces)")
    IDs = np.empty(10, dtype=int)
    idx = 0
    for i in range(10):
        try:
            IDs[idx] = int(input(f"Passenger ID {i+1}: ").strip())
            idx += 1
        except ValueError:
            print("Invalid Passenger ID.")
            return

    print("\n===INSERTING REQUESTS INTO HEAP===\n")
    insertCount =0
    while insertCount < 10:
        passengerID = IDs[insertCount]
        print(f"\n  Requesting pickup for Passenger #{passengerID}...")
        dispatcher.requestPickup(passengerID)
        print(f"  Current heap count: {heap._count}")
        insertCount += 1

    print("\n===DISPATCHING REQUESTS===\n")
    dispatchCount = 0
    while dispatchCount< 5 and heap._count > 0:
        print(f"\n  Dispatching next request...")
        dispatcher.dispatch()
        print(f"  Current heap count: {heap._count}")
        dispatchCount += 1

    print(f"\n===DEMO COMPLETE===\n")
    print(f"Total requests inserted: {insertCount}")
    print(f"Total requests dispatched: {dispatchCount}")
    print(f"Remaining in Heap: {heap._count}")


#main loop
def main():

    dispatcher = doSetup()

    while True:
        displayMenu()
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            requestPickup(dispatcher)
        elif choice == '2':
            dispatchNext(dispatcher)
        elif choice == '3':
            updateMembershipTier(dispatcher)
        elif choice == '4':
            displayHeapState(dispatcher._heap)
        elif choice == '5':
            displayAvailableDrivers(dispatcher._driverTable)
        elif choice == '6':
            displaySummary(dispatcher._graph, dispatcher._passengerTable, dispatcher._driverTable, dispatcher._heap)
        elif choice == '7':
            automate(dispatcher, dispatcher._heap)
        elif choice == '0':
            print("Exiting...")
            sys.exit()

if __name__ == "__main__":
    main()