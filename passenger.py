#Author: Nur Majid
#Date: 2026-05-30
#Description: This module defines the Passenger class, which represents a passenger record in the ride-hailing service. Each Passenger object contains fields for PassengerID, Name, PickupLocation, and MembershipTier, along with getters and setters for each field. The constructor includes validation to ensure that the data provided for each field is valid (e.g., PassengerID must be a positive integer, MembershipTier must be between 1 and 5). The Passenger class is used by the Dispatcher to manage passenger records and facilitate the matching of drivers to passengers based on their information and preferences.


"""
Define your passenger record with fields: PassengerID (integer), Name, PickupLocation, MembershipTier (1–5, where 1 = Platinum / highest); and define any new fields in addition to the given ones if necessary. 
 -> Implement a class with the four fields, getters/setters, validation in constructor.
"""

class Passenger:

    #set the data fields through constructor to validate before processing 
    def __init__(self, passengerID, name, pickupLocation, membershipTier):
        self.setPassengerID(passengerID)
        self.setName(name)
        self.setPickupLocation(pickupLocation)
        self.setMembershipTier(membershipTier)


    #GETTERS
    def getPassengerID(self):
        return self._passengerID


    def getName(self):
        return self._name


    def getPickupLocation(self):
        return self._pickupLocation


    def getMembershipTier(self):
        return self._membershipTier


    #SETTERS with validation
    def setPassengerID(self, passengerID):
        if not isinstance(passengerID, int) or passengerID <= 0:
            raise ValueError("PassengerID must be a positive integer.")
        self._passengerID = passengerID


    def setName(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string.")
        self._name = name


    def setPickupLocation(self, pickupLocation):
        if not isinstance(pickupLocation, str) or not pickupLocation.strip():
            raise ValueError("PickupLocation must be a non-empty string.")
        self._pickupLocation = pickupLocation


    def setMembershipTier(self, membershipTier):
        if not isinstance(membershipTier, int) or membershipTier < 1 or membershipTier > 5:
            raise ValueError("MembershipTier must be an integer between 1 and 5.")
        self._membershipTier = membershipTier


    #presenting passenger info    
    def __str__(self):
        return (f"#{str(self._passengerID):<5} | {str(self._name):<20} | {str(self._pickupLocation):<15} | {str(self._membershipTier):<5}")