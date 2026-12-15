#Author: Nur Majid
#Date: 2026-05-30
#Description: This module defines the DSAGraphNode class, which represents a vertex in the graph data structure used to model the road network for the ride-hailing service. Each DSAGraphNode has a label, a value, and an adjacency list that stores its neighboring vertices and the weights of the edges connecting them. The class includes methods for adding edges, retrieving adjacent vertices, and managing traversal states for algorithms like Dijkstra's. The DSAGraphNode is used by the DSAGraph class to build the graph and perform operations such as finding the shortest paths between locations.


#Ref.: LinkedList is from W4 and W6-Graphs

 
from DSALinkedList import DSALinkedList as linkedList
 
"""
Update graph to be weighted:
- Add a weight parameter to the addEdge method of DSAGraphNode.
- Update the adjacency list to store both the neighbour and the weight of the edge.
- Modify the getAdjacent method to return both the neighbour and the weight.
- store a neighbour reference together with its weight
    ---> E.g. CBD's list: [Edge(Airport,15), Edge(University,10), Edge(SuburbN,12), Edge(Mall,8)]
"""

class _DSAEdge:

    #CONSTRUCTOR
    def __init__(self, neighbour, weight):
        self.neighbour = neighbour
        self.edge = weight


    def getLabel(self):
        return self.neighbour


    def getWeight(self):
        return self.edge


    def getNeighbour(self):
        return self.neighbour
    

    def setWeight(self, weight):
        self.edge = weight

    
    #dunder method for comparison by neighbour only
    def __eq__(self, other):
        if other == None:
            return False
        return self.neighbour == other.neighbour
    

    
class DSAGraphNode:
    #CONSTRUCTOR
    def __init__(self, inLabel, inValue):
        self.label = inLabel
        self.value = inValue
        self.links = linkedList()

        #distance with infinity & previous for dijkstra's algo table
        self.distance = float('inf') 
        self.previous = None
        self.visited = False        


    #GETTERS
    def getLabel(self):
        return self.label


    def getValue(self):
        return self.value



    def getAdjacent(self):
        return self.links
    

    def getVisited(self):
        return self.visited
    

    def getDistance(self):
        return self.distance
    
    
    def getPrevious(self):
        return self.previous
    

    #MUTATORS
    def addEdge(self, vertex, weight):
        newEdge = _DSAEdge(vertex, weight)
        self.links.insertLast(newEdge)


    def setVisited(self):
        self.visited = True


    def clearVisited(self):
        self.visited = False


    def setDistance(self, distance):
        self.distance = distance
    

    def setPrevious(self, previous):
        self.previous = previous


    #reset traversals states
    def resetTraversal(self):
        self.distance = float('inf')
        self.previous = None
        self.visited = False


    """COMPARISON DUNDER METHODS:
    - Allow graph nodes to be compared by their labels
    """
    def __lt__(self, other):
        return self.label < other.label
    

    def __gt__(self, other):
        return self.label > other.label
    

    def __le__(self, other):
        return self.label <= other.label


    def __ge__(self, other):
        return self.label >= other.label


    def __eq__(self, other):
        if other == None:
            return False
        return self.label == other.label