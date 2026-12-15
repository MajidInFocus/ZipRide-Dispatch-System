#Author: Nur Majid
#Date: 2026-05-30
#This module defines the Driver class, which represents a driver in the system. Each driver has a unique ID, name, current location, and availability status. The class includes methods for getting and setting these attributes, as well as validation to ensure that the data is consistent and accurate. The Driver class is used by the Dispatcher to match drivers with incoming pickup requests based on their availability and proximity to the passenger's location.



"""
Define driver record with fields: DriverID (integer), Name, CurrentLocation (node in Graph), AvailabilityStatus (Available, Busy, Offline); you can define any new fields in addition to the given ones if necessary
"""

class Driver:

    #set the data fields through constructor to validate before processing 
    def __init__(self, driverID, name, currentLocation, availabilityStatus):
        self.setDriverID(driverID)
        self.setName(name)
        self.setCurrentLocation(currentLocation)
        self.setAvailabilityStatus(availabilityStatus)


    #GETTERS
    def getDriverID(self):
        return self._driverID


    def getName(self):
        return self._name


    def getCurrentLocation(self):
        return self._currentLocation


    def getAvailabilityStatus(self):
        return self._availabilityStatus
    
    
    #SETTERS with validation
    def setDriverID(self, driverID):
        if not isinstance(driverID, int) or driverID <= 0:
            raise ValueError("DriverID must be a positive integer.")
        self._driverID = driverID


    def setName(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string.")
        self._name = name


    def setCurrentLocation(self, currentLocation):
        if not isinstance(currentLocation, str) or not currentLocation.strip():
            raise ValueError("CurrentLocation must be a non-empty string.")
        self._currentLocation = currentLocation


    def setAvailabilityStatus(self, availabilityStatus):
        valid_statuses = {"Available", "Busy", "Offline"}
        if availabilityStatus not in valid_statuses:
            raise ValueError(f"AvailabilityStatus must be one of {valid_statuses}.")
        self._availabilityStatus = availabilityStatus
    

    #presenting driver info
    def __str__(self):
        return (f"#{str(self._driverID):<5} | {str(self._name):<20} | {str(self._currentLocation):<15} | {str(self._availabilityStatus):<10}")
