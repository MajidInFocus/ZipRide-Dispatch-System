#Author: Nur Majid
#Date: 2026-05-30
#Description: This module defines the PickupRequest class, which represents a pickup request in the ride-hailing service. Each PickupRequest object contains a Passenger, a Driver, an estimated pickup time (T), and a computed priority based on the passenger's membership tier and the estimated pickup time. The class includes methods for getting and setting these fields, as well as a method to recalculate the priority if the estimated pickup time changes. The PickupRequest class also implements comparison operators to allow for sorting based on either estimated pickup time or passenger ID, depending on the specified sort key. This class is used by the Dispatcher to manage and prioritize pickup requests effectively.


"""
PickupRequest record.
    -> A pickup request bundles together the data the dispatch system needs to decide WHO picks up WHO and WHEN. 
--> Each request is created by the dispatcher after it has:
    1) found the nearest available driver for a passenger, and
    2) computed T estimated pickup time (T) through Dijkstra.
-->  Ordered by priority, highest priority dispatched first
-->  End-of-day pickup records sorted by T

Priority = (6 - M) + 1000 / T. where M = MembershipTier (1 = highest), T = EstimatedPickupTime in minutes. 
===>Special case: if T = 0...same location => instant pickup
    
*Higher priority value = more urgent = dispatched first.
"""

from passenger import Passenger
from driver import Driver


#to ensure instant pickup and avoid zero division error
specialPickupPriorityBase = 1000000

class PickupRequest:

    def __init__(self, passenger, driver, T):

        self.setPassenger(passenger)
        self.setDriver(driver)
        self.setT(T)
        self._priority = self._computePriority()

        #sorting based on T by default
        self._sortKey = 'T'

    #GETTERS
    def getPassenger(self):
        return self._passenger
    
    
    def getDriver(self):
        return self._driver
    
    
    def getT(self):
        return self._T
    

    def getPriority(self):
        return self._priority


    def getSortKey(self):
        return self._sortKey
    

    def _getSortValue(self):
        if self._sortKey == 'T':
            return self._T
        elif self._sortKey == 'passengerID':
            return self._passenger.getPassengerID()
        else:
            raise ValueError("Invalid sort key")
    

    def setSortKey(self, key):
        if key not in ['T', 'passengerID']:
            raise ValueError("Sort key must be either 'T' or 'passengerID'")
        self._sortKey = key
    

    #SETTERS with validation
    def setPassenger(self, passenger):
        if not isinstance(passenger, Passenger):
            raise ValueError("Passenger must be a Passenger object")
        self._passenger = passenger


    def setDriver(self, driver):
        if not isinstance(driver, Driver):
            raise ValueError("Driver must be a Driver object")
        self._driver = driver


    def setT(self, T):
        if not isinstance(T, (int, float)):
            raise ValueError("Estimated pickup time must be a numeric value")
        if T < 0:
            raise ValueError("Estimated pickup time cannot be negative")
        self._T = T


    #recompute priority
    def reCalculatePriority(self):
        self._priority = self._computePriority()
        return self._priority


    #compute priority based on the formula
    def _computePriority(self):
        M = self._passenger.getMembershipTier()
        T = self._T

        if T == 0:
            return (6 - M) + specialPickupPriorityBase
        else:
            return (6 - M) + 1000 / T
        
        
    #presenting pickup request info
    def __str__(self):
        return (f"Request: Passenger #{self._passenger.getPassengerID()} (Tier {self._passenger.getMembershipTier()}) --> Driver {self._driver.getDriverID()} | T: {self._T} mins | Priority: {self._priority}")
    

    #Dunder method for sorting comparison.
    def __lt__(self, other):
        return self._getSortValue() < other._getSortValue()

    def __gt__(self, other):
        return self._getSortValue() > other._getSortValue()

    def __le__(self, other):
        return self._getSortValue() <= other._getSortValue()

    def __ge__(self, other):
        return self._getSortValue() >= other._getSortValue()
    
    def __eq__(self, other):
        if other == None:
            return False
        return self._getSortValue() == other._getSortValue()

    