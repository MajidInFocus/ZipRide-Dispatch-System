#Author: Nur Majid
#Date: 2026-05-30
#Description: This module serves as a test harness for the DSAHashTable class, allowing users to interact with the hash table through a command-line interface. The test harness provides a menu of options for loading passenger and driver records from CSV files, inserting new records manually, searching for records by ID, deleting records by ID, displaying all records, showing statistics about the hash table (such as load factor and number of items), and demonstrating collision probing using double hashing. The test harness uses the Passenger and Driver classes to create objects that are stored in the hash table, and it includes error handling for various scenarios such as duplicate entries and invalid input. The DSAHashTable is used by the Dispatcher to manage passenger and driver records efficiently. 


"""
A menu that allows the user to:
  
  1. Load passengers/drivers from CSV files
    --> display loaded passengers/drivers for every 10 inserts
  2. Insert a passenger/driver -> NO DUPLICATES
  3. Search a passenger/driver by ID
  4. Delete a passenger/driver by ID
  5. Display current load factor of the hash table
  6. Exit the test harness
""" 

import sys
from DSAHashMap import DSAHashTable as HashMap
from passenger import Passenger
from driver import Driver


#load passengers and drivers from CSV files
"""
Headers: ID, Name, Pickup Location, membership tier. 
-> Skip headers.
==> report load factor every 10 inserts
"""
def loadPassengers(filename, hashMap):

    file = open(filename, 'r')
    rawLines = file.readlines()
    file.close()

    loadedPassengers = 0
    skippedPassengers = 0
    lineNum = 0

    while lineNum < len(rawLines):
        line = rawLines[lineNum].strip()

        if line != "":
            parts = line.split(',')

            #check for correct number of fields
            if len(parts) >= 4:
                try:
                    passengerID = int(parts[0].strip())
                except ValueError:
                    lineNum += 1
                    continue

                name = parts[1].strip()
                pickupLocation = parts[2].strip()
                try:
                    tier = int(parts[3].strip())
                except ValueError:
                    print(f"Invalid tier for passenger {passengerID}, SKIPPED")
                    skippedPassengers += 1
                    lineNum += 1
                    continue

                #Passenger object
                try:
                    passengerObject = Passenger(passengerID, name, pickupLocation, tier)
                except ValueError as e:
                    print(f"Error creating passenger {passengerID}: {e}, SKIPPED")
                    skippedPassengers += 1
                    lineNum += 1
                    continue

                #insert into hash table
                try:
                    hashMap.put(passengerID, passengerObject)
                    loadedPassengers += 1

                    if loadedPassengers % 10 == 0:
                        print(f"Loaded {loadedPassengers} passengers, current load factor: {hashMap.numItems / hashMap.size:.2f}")

                except KeyError:
                    print(f"Duplicate passenger ID {passengerID}, SKIPPED")
                    skippedPassengers += 1

        lineNum += 1

    print(f"Finished loading passengers. Total loaded: {loadedPassengers}, total skipped: {skippedPassengers}")


#load drivers from CSV file
"""Headers: ID, Name, Current Location, Availability Status"""
def loadDrivers(filename, hashMap):

    file = open(filename, 'r')
    rawLines = file.readlines()
    file.close()

    loadedDrivers = 0
    skippedDrivers = 0
    lineNum = 0

    while lineNum < len(rawLines):
        line = rawLines[lineNum].strip()

        if line != "":
            parts = line.split(',')

            #check for correct number of fields
            if len(parts) >= 4:
                try:
                    driverID = int(parts[0].strip())
                except ValueError:
                    lineNum += 1
                    continue

                name = parts[1].strip()
                driverLocationype = parts[2].strip()
                status = parts[3].strip()
                
                
                #Driver object
                try:
                    driverObject = Driver(driverID, name, driverLocationype, status)

                except ValueError as e:
                    print(f"Error creating driver {driverID}: {e}, SKIPPED")
                    skippedDrivers += 1
                    lineNum += 1
                    continue

                #insert into hash table
                try:
                    hashMap.put(driverID, driverObject)
                    loadedDrivers += 1

                    if loadedDrivers % 10 == 0:
                        print(f"Loaded {loadedDrivers} drivers, current load factor: {hashMap.numItems / hashMap.size:.2f}")

                except KeyError:
                    print(f"Duplicate driver ID {driverID}, SKIPPED")
                    skippedDrivers += 1

        lineNum += 1

    print(f"Finished loading drivers. Total loaded: {loadedDrivers}, total skipped: {skippedDrivers}")


#Menu
def displayMenu():
    print()
    print("="*50)
    print("Hash Map Test Harness Menu")
    print("="*50)
    print(" 1. Load passengers")
    print(" 2. Load drivers")
    print(" 3. Insert a record (P or D)")
    print(" 4. Search a record by ID")
    print(" 5. Delete a record by ID")
    print(" 6. Display ALL records")
    print(" 7. Display stats")
    print(" 8. Collision Probing (DOUBLE HASHING)")
    print(" 9. Exit")


#Helpers

def doLoadPassengers(passengerTable):
    filename = input("Enter passenger CSV filename: ").strip()
    try:
        loadPassengers(filename, passengerTable)
    except FileNotFoundError:
        print("File not found.")

def doLoadDrivers(driverTable):
    filename = input("Enter driver CSV filename: ").strip()
    try:
        loadDrivers(filename, driverTable)
    except FileNotFoundError:
        print("File not found.")


#manual insert
def doInsert(passengerTable, driverTable):

    recordType = input("Insert Passenger (P) or Driver (D): ").strip().upper()

    if recordType == 'P':
        passengerID = int(input("  Enter passenger ID: ").strip())
        name = input("  Enter passenger name: ").strip()
        pickupLocation = input("  Enter pickup location: ").strip()
        try:
            tier = int(input("  Enter membership tier (integer): ").strip())
        except ValueError:
            print("Invalid tier, must be an integer.")
            return

        try:
            passengerObject = Passenger(passengerID, name, pickupLocation, tier)
            passengerTable.put(passengerID, passengerObject)
            print(f"Passenger {passengerID} inserted successfully.")
        except ValueError as e:
            print(f"Error creating passenger: {e}")
        except KeyError:
            print(f"Duplicate passenger ID {passengerID}, insertion failed.")

    elif recordType == 'D':
        driverID = int(input("  Enter driver ID: ").strip())
        name = input("  Enter driver name: ").strip()
        driverLocationype = input("  Enter current location: ").strip()
        status = input("  Enter availability status (Available, Busy, Offline): ").strip()

        try:
            driverObject = Driver(driverID, name, driverLocationype, status)
            driverTable.put(driverID, driverObject)
            print(f"Driver {driverID} inserted successfully.")
        except ValueError as e:
            print(f"Error creating driver: {e}")
        except KeyError:
            print(f"Duplicate driver ID {driverID}, insertion failed.")
    else:
        print("Invalid record type.")


#search by ID
def doSearch(passengerTable, driverTable):
    recordType =input("Search Passenger (P) or Driver (D): ").strip().upper()
    recordID = int(input("  Enter record ID to search: ").strip())

    if recordType == 'P':
        if passengerTable.hasKey(recordID):
            record = passengerTable.get(recordID)
            print(f"Passenger found: {record}")
        else:
            print("Passenger not found.")
    elif recordType == 'D':
        if driverTable.hasKey(recordID):
            record = driverTable.get(recordID)
            print(f"Driver found: {record}")
        else:
            print("Driver not found.")
    else:
        print("Invalid record type.")


#delete by ID
def doDelete(passengerTable, driverTable):

    recordType = input("Delete Passenger (P) or Driver (D): ").strip().upper()
    recordID = int(input("  Enter record ID to delete: ").strip())

    if recordType == 'P':
        try:
            passengerTable.remove(recordID)
            print(f"Passenger {recordID} deleted successfully.")
        except KeyError:
            print("Passenger not found.")
    elif recordType == 'D':
        try:
            driverTable.remove(recordID)
            print(f"Driver {recordID} deleted successfully.")
        except KeyError:
            print("Driver not found.")
    else:
        print("Invalid record type.")


#display all records
def doDisplayAll(passengerTable, driverTable):
    print("\t\t\tPASSENGERS")  
    print(f"{'ID':<5}  | {'Name':<20} | {'Pickup Location':<15} | {'Tier':<5}")
    print('-'*50)
    for entry in passengerTable.hashArray:
        if entry.getState() == 1:
            print(entry.getValue())

    print("\n\t\t\tDRIVERS")
    print(f"{'ID':<5}  | {'Name':<20} | {'Location':<15} | {'Status':<10}")
    print('-'*50)
    for entry in driverTable.hashArray:
        if entry.getState() == 1:
            print(entry.getValue())


#display statistics: LF, number of items, size of table
def doDisplayStatistics(passengerTable, driverTable):
    print("\t\tSTATS\n")
    print('-'*30)
    print("Passenger Stats:\n")
    print(f"    Passenger table Load factor: {passengerTable.getLoadFactor():.2f}")
    print(f"    Number of passengers: {passengerTable.items()}")
    print(f"    Passenger table size: {passengerTable.capacity()}")
    print("\nDriver Stats:\n")
    print(f"    Driver table Load factor: {driverTable.getLoadFactor():.2f}")
    print(f"    Number of drivers: {driverTable.items()}")
    print(f"    Driver table size: {driverTable.capacity()}")


#DEMO COLLION PROBING
def demoCollisionProbing():

    print("\t\tDEMO COLLISION PROBING\n")
    print('-'*50)
    print("Enter a list of keys for Collision Demo for 31-Multiplier Hash Function")
    collisionKeys = input("Enter key separated by spaces: ").strip().split(' ')

    #create a small hash table to force collisions
    hashTable = HashMap(15)


    print("\nTable size: ", hashTable.capacity())
    print()

    print(f"{'Key':<5}  |   {'Hash Index':<15}   |   {'Step Size':<10}")
    for key in collisionKeys:
        firstHash = hashTable.hash(key)
        secondHash = hashTable.secondHash(key)
        print(f"{key:<5}  |   {firstHash:<15}   |   {secondHash:<10}")
    print()


    # Insert keys into the hash table and show probing sequence
    for key in collisionKeys:
        firstHash = hashTable.hash(key)
        secondHash = hashTable.secondHash(key)

        #keep track of the probing sequence
        idx = firstHash
        trace = [idx]

        while(hashTable.hashArray[idx].getState() == 1):
            idx = (idx + secondHash) % hashTable.capacity()
            trace.append(idx)

        print(f"Key:  {key}   -->      {trace}")


        #check for duplicates before inserting
        if hashTable.hasKey(key):
            print(f"Duplicate key '{key}' detected, skipping insertion.")
            continue
        hashTable.put(key, f"Value for {key}")


    print("\nFinal hash table state:")
    states = {0: "Empty", 1: "Occupied", -1: "Deleted"}
    print(f"{'Index':<5} | {'State':<10} | {'Key':<5} | {'Value':<5}")
    print('-'*50)
    for i in range(hashTable.capacity()):
        entry = hashTable.hashArray[i]
        State = states.get(entry.getState(), "Unknown")
        print(f"{i:<5} | {State:<10} | {str(entry.getKey()):<5} | {str(entry.getValue()):<5}")


#Main loop
def main():
    passengerTable = HashMap(25)
    driverTable = HashMap(25)

    while True:
        displayMenu()
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            doLoadPassengers(passengerTable)
        elif choice == '2':
            doLoadDrivers(driverTable)
        elif choice == '3':
            doInsert(passengerTable, driverTable)
        elif choice == '4':
            doSearch(passengerTable, driverTable)
        elif choice == '5':
            doDelete(passengerTable, driverTable)
        elif choice == '6':
            doDisplayAll(passengerTable, driverTable)
        elif choice == '7':
            doDisplayStatistics(passengerTable, driverTable)
        elif choice == '8':
            demoCollisionProbing()
        elif choice == '9':
            print("Exiting...")
            sys.exit(0)
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()