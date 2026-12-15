#Author: Nur Majid
#Date: 2026-05-30
#This module defines the Dispatcher class, which is responsible for handling incoming pickup requests, matching them with available drivers, and dispatching them based on priority. The Dispatcher interacts with the graph to compute estimated pickup times, and it manages the heap to ensure that requests are processed in the correct order of priority.



"""
For each incoming pickup request:
    1) Retrieve all drivers with AvailabilityStatus = 'Available' from the driver hash table
    2) For each available driver: Use the Graph to compute the shortest EstimatedPickupTime (T)
    3) Select the driver with the minimum T (nearest driver)
    4) Use this T value in the priority calculation 

fields:
    -> reference to the graph
    -> reference to the passenger hash table
    -> reference to the driver hash table
    -> reference to the heap cuz requests go there after creation
methods:
Behaviour (methods):
    -> requestPickup(passengerID): lookup, find nearest driver, build the request, push into heap
    -> dispatchNext(): pop the highest-priority request from the heap, mark the driver busy, return the dispatched request
    -> updateMembershipTier(passengerID, newTier): update passenger record, find open request (if any), recalculate priority, re-inserts into heap
"""

from pickUpRequest import PickupRequest 

import numpy as np

class Dispatcher:
    def __init__(self, graph, passengerTable, driverTable, heap):
        self._graph = graph
        self._passengerTable = passengerTable
        self._driverTable = driverTable
        self._heap = heap

    
    def requestPickup(self, passengerID):

        #look up the passenger
        try:
            passenger = self._passengerTable.get(passengerID)
        except KeyError:
            print(f"   Passenger #{passengerID} not found. Request rejected.")
            return None
        
        pickupLocation = passenger.getPickupLocation()

        #find nearest available driver
        nearestDriver, T = self._findNearestAvailableDriver(pickupLocation)

        if nearestDriver == None:
            print(f"  Request rejected for Passenger #{passengerID}.")
            return None
        
        #build the request and push it into the heap
        request = PickupRequest(passenger, nearestDriver, T)
        self._heap.add(request.getPriority(), request)

        #print in the form: { Request Created: Passenger #X (Tier Y) --> Driver #Z (Name) | T: W mins | Priority: P }
        print(f"   Request created:")
        print(f"      Passenger #{passenger.getPassengerID()} (Tier {passenger.getMembershipTier()}) "
              f"--> Driver #{nearestDriver.getDriverID()} ({nearestDriver.getName()}) "
              f"| T: {T:.1f} mins | Priority: {request.getPriority():.2f}")

        return request
    
    
    def dispatch(self):
        if self._heap._count == 0:
            print("  No requests to dispatch.")
            return None
        
        heapEntry = self._heap.remove()
        request = heapEntry.getValue()

        #update driver status to Busy
        driver = request.getDriver()
        driver.setAvailabilityStatus("Busy")


        #print in the form: { DISPATCHED: Passenger #X --> Driver #Y (Name) | Priority: Z }
        print(f"   DISPATCHED:")
        print(f"      Passenger #{request.getPassenger().getPassengerID()} "
              f"--> Driver #{driver.getDriverID()} ({driver.getName()}) "
              f"| Priority: {request.getPriority():.2f}")
        print(f"      Driver #{driver.getDriverID()} status -> Busy")

        return request
    

    def completePickup(self, driver):
        driver.setAvailabilityStatus("Available")
        print(f"  Driver #{driver.getName()} has completed the pickup. Status: {driver.getAvailabilityStatus()}")


    #if membership tier changes --> update the request's priority in the heap
    def updateMembershipTier(self, passengerID, newTier):
            
        #look up the passenger
        try:
            passenger = self._passengerTable.get(passengerID)
        except KeyError:
            print(f"  Passenger #{passengerID} not found. Cannot update tier.")
            return False
        
        #validate new tier
        try:
            passenger.setMembershipTier(newTier)
        except ValueError as e:
            print(f"  Invalid membership tier for Passenger #{passengerID}: {e}")
            return False
        
        #find the request in the heap
        temp = np.empty(self._heap._count, dtype=object) 
        idx = 0
        while self._heap._count > 0:
                temp[idx] = self._heap.remove().getValue()
                idx += 1

        #rebuild the heap with updated priorities
        for request in temp:
                request.reCalculatePriority()
                self._heap.add(request.getPriority(), request)

        return True


    #Helper to find the nearest available driver and their estimated pickup time
    def _findNearestAvailableDriver(self, pickupLocation):

        if not self._graph.hasVertex(pickupLocation):
            print(f"  Pickup location '{pickupLocation}' not found in graph.")
            return None, None
        
        #all available drivers
        availableDrivers = self._getAllAvailableDrivers()
        if len(availableDrivers) == 0:
            print("  No available drivers at the moment.")
            return None, None
        
        self._graph.dijkstra(pickupLocation)

        nearestDriver = None
        minT = float('inf')

        skippedDrivers = np.empty(len(availableDrivers), dtype=object)
        skipIdx = 0
        
        for driver in availableDrivers:
            try:
                driverVertex = self._graph.getVertex(driver.getCurrentLocation())
            except Exception:
                skippedDrivers[skipIdx] = driver
                skipIdx += 1
                continue
            
            T= driverVertex.getDistance()
            if T< minT:
                minT = T
                nearestDriver = driver

        #print the number of skipped drivers
        #then print each skipped driver with their ID and location
        if skipIdx > 0:
            print(f"  Skipped {skipIdx} available drivers due to unreachable locations.")

        for i in range(skipIdx):
            driver = skippedDrivers[i]
            print(f"    - Driver #{driver.getDriverID()} ({driver.getCurrentLocation()})")
            
        if nearestDriver == None or minT == float('inf'):
            print(f"  No available drivers can reach {pickupLocation}.")
            return None, None
        
        #set driver status to Busy
        nearestDriver.setAvailabilityStatus("Busy")
            
        return nearestDriver, minT
    

    def _getAllAvailableDrivers(self):
        availableDrivers = np.empty(self._driverTable.numItems, dtype=object)
        idx = 0
        for driver in self._driverTable.getAllValues():
            if driver.getAvailabilityStatus() == "Available":
                availableDrivers[idx] = driver
                idx += 1

        #iterate over only the filled portion of the array
        availableDrivers = availableDrivers[:idx]
        
        return availableDrivers
    

