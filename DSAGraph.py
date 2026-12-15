#Author: Nur Majid
#Date: 2026-05-30
#Description: This module defines the DSAGraph class, which represents a graph data structure used to model the road network for the ride-hailing service. The graph consists of vertices (representing locations) and edges (representing roads between locations with associated weights such as travel time). The DSAGraph class includes methods for adding and deleting vertices and edges, checking adjacency, performing breadth-first search (BFS) and depth-first search (DFS) traversals, and implementing Dijkstra's algorithm to compute the shortest paths between locations. The graph is used by the Dispatcher to calculate estimated pickup times for drivers based on their proximity to passengers.


#ref.: from W3, W4, and W6 - refactored

"""ref. for Dijkstra's algorithm: 
- Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). Introduction to algorithms (4th ed., sections 24.3 Dijkstra’s algorithm). MIT Press. 
https://www.cs.mcgill.ca/~akroit/math/compsci/Cormen%20Introduction%20to%20Algorithms.pdf 

DIJKSTRA(G, w, s):
    1. INITIALIZE-SINGLE-SOURCE (G, s)
    2. S ← ∅
    3. Q ← V[G]
    4. while Q ≠ ∅
    5.     u ← EXTRACT-MIN(Q)
    6.     S ← S ∪ {u}
    7.     for each vertex v ∈ G.Adj[u]
    8.         RELAX(u, v, w)
"""




import DSAGraphNode as graphNode
import numpy as np

from DSAStack import DSAStack as Stack
from DSAQueue import DSAQueue as Queue
from DSALinkedList import DSALinkedList as linkedList

import DSAsorts as Sorts



class DSAGraph:

    def __init__(self):
        self.vertices = linkedList()   


    def getVertex(self, label):
        current = self.vertices.head
        while current != None:
            if current.value.getLabel() == label:
                return current.value
            current = current.next
        raise Exception(f"Vertex with label {label} not found.")


    #ACCESSORS 
    def hasVertex(self, label):
        try:
            self.getVertex(label)
            return True
        except Exception:
            return False


    def getVertexCount(self):
        return self.vertices.getCount()


    """
    STEPS:
    1. Sum the size of every vertex's neighbour list
    2. Divide the sum by 2
    3. Return the whole number result.
    """
    def getEdgeCount(self):
        count = 0
        current = self.vertices.head
        while current != None:
            adjacent = current.value.getAdjacent()
            count += adjacent.getCount()
            current = current.next

        return count // 2


    def isAdjacent(self, label1, label2):
        vertex1 = self.getVertex(label1)
        vertex2 = self.getVertex(label2)

        adjacent = vertex1.getAdjacent()
        currentVertex = adjacent.head
        while currentVertex != None:
            if currentVertex.value.getNeighbour() == vertex2:
                return True
            currentVertex = currentVertex.next

        return False


    #return the weight of the edge between two vertices
    def getEdgeWeight(self, label1, label2):
        vertex1 = self.getVertex(label1)
        vertex2 = self.getVertex(label2)

        adjacent = vertex1.getAdjacent()
        currentEdge = adjacent.head
        while currentEdge != None:
            if currentEdge.value.getNeighbour() == vertex2:
                return currentEdge.value.getWeight()
            currentEdge = currentEdge.next
        
        raise Exception(f"Edge between {label1} and {label2} is not found.")
    

    #return the list of adjacent vertices
    def getAdjacent(self, label):
        vertex = self.getVertex(label)

        return vertex.getAdjacent()


    #MUTATORS
    def addVertex(self, label, value=None):

        if value is None:
            value = label
        if self.hasVertex(label):
            raise Exception(f"Vertex with label {label} already exists")

        newVertex = graphNode.DSAGraphNode(label, value)
        self.vertices.insertLast(newVertex)


    def addEdge(self, label1, label2, weight):

        if weight < 0:
            raise Exception("Weight can't be negative")
        
        vertex1 = self.getVertex(label1)
        vertex2 = self.getVertex(label2)

        if self.isAdjacent(label1, label2):
            raise Exception(f"Edge between {label1} and {label2} already exists")
        
        #add the edge in BOTH directions
        vertex1.addEdge(vertex2, weight)
        vertex2.addEdge(vertex1, weight)


    """
    DELETION STEPS:
    - get the vertex to delete
    - unlink the vertex from its neighbours 
    - get neighbour list of vertex to delete
    - delete through the neighbour list
    - *use _DSAEdge.__eq__ 
    """
    def deleteVertex(self, label):
        
        vertexToDelete = self.getVertex(label)

        adjCurrent = vertexToDelete.getAdjacent().head

        while adjCurrent != None:
            neighbour = adjCurrent.value.getNeighbour()

            #find the edge in the neighbour's adjacency list 
            findEdge = graphNode._DSAEdge(vertexToDelete, 0)
            neighbour.getAdjacent().remove(findEdge)

            adjCurrent = adjCurrent.next

        #Unlink the vertex from the master list of vertices
        self.vertices.remove(vertexToDelete)
    

    def deleteEdge(self, label1, label2):
        vertex1 = self.getVertex(label1)
        vertex2 = self.getVertex(label2)

        #remove the link in BOTH directions
        findEdge1 = graphNode._DSAEdge(vertex2, 0)
        findEdge2 = graphNode._DSAEdge(vertex1, 0)
        vertex1.getAdjacent().remove(findEdge1)
        vertex2.getAdjacent().remove(findEdge2)


    # HELPERS
    def _resetAllTraversalStates(self):

        currentVertex = self.vertices.head

        while currentVertex != None:
            vertex = currentVertex.value
            vertex.resetTraversal()
            currentVertex = currentVertex.next


    #return sorted array of a vertex's neighbours (alphabetical)
    def _getSortedNeighbours(self, vertex):

        adjcentList = vertex.getAdjacent()
        count = adjcentList.getCount()

        neighbours = np.empty(count, dtype=object)

        adjCurrent = adjcentList.head
        i = 0
        while adjCurrent != None:
            neighbours[i] = adjCurrent.value.getNeighbour()
            adjCurrent = adjCurrent.next
            i += 1

        Sorts.insertionSort(neighbours)

        return neighbours



    """BFS --> return vertices grouped by level
    STEPS:
        1. Create a queue and enqueue the starting vertex
        2. Mark the starting vertex as visited
        3. While the queue is not empty:
            a. Dequeue a vertex from the queue and add it to the current level group
            b. For each unvisited neighbour of the dequeued vertex:
                i. Mark the neighbour as visited
                ii. Enqueue the neighbour
            c. If the current level group is not empty, add it to the result list and start a new level group
        4. Return the result list containing vertices grouped by level
    """
    def BFS(self, startLabel):

        self._resetAllTraversalStates()
        startVertex = self.getVertex(startLabel)

        levels = linkedList()
        processingQueue = Queue(maxCapacity=self.getVertexCount() + 1) 

        startVertex.setVisited()
        processingQueue.enqueue(_LevelEntry(startVertex, 0))
        currentLevelNum =  0
        
        currentLevelList = linkedList()

        while processingQueue.isEmpty() != True:

            currentEntry = processingQueue.dequeue()
            currentVertex = currentEntry.getVertex()
            currentLevel = currentEntry.getLevel()

            if currentLevel != currentLevelNum:
                levels.insertLast(currentLevelList)
                currentLevelList = linkedList()
                currentLevelNum = currentLevel

            currentLevelList.insertLast(currentVertex)

            sortedNeighbours = self._getSortedNeighbours(currentVertex)
            for neighbour in sortedNeighbours:
                if neighbour.getVisited() != True:
                    neighbour.setVisited()
                    processingQueue.enqueue(_LevelEntry(neighbour, currentLevel + 1))

        if currentLevelList.getCount() > 0:
            levels.insertLast(currentLevelList)

        return levels
    

    """DFS --> detect cycles in the graph and return the vertices of the cycle
    Cycle detection:
        - track parent vertices during DFS traversal; if a visited vertex is encounted --> cycle exists
        - record the path starting from current vertex back to the parent vertex where the cycle is detected
        - return the recorded path as the cycle vertices list

    NOTE: iterate all vertices to find any isolated cycles as well
    """
    def DFS(self, startLabel):

        self._resetAllTraversalStates()

        startVertex = self.getVertex(startLabel)

        path = linkedList()

        cycleVertices = self._cycleDFS(startVertex, None, path)
        if cycleVertices != None:
            return cycleVertices
        
        currentVertex = self.vertices.head
        while currentVertex != None:
            vertex = currentVertex.value
            if vertex.getVisited() != True:
                path = linkedList()
                cycleVertices = self._cycleDFS(vertex, None, path)
                if cycleVertices != None:
                    return cycleVertices

            currentVertex = currentVertex.next

        #empty list if no cycle is found
        return linkedList()        
    

    #helper for DFS cycle detection
    def _cycleDFS(self, vertex, parent, path):

        vertex.setVisited()
        path.insertLast(vertex)

        sortedNeighbours = self._getSortedNeighbours(vertex)

        for neighbour in sortedNeighbours:

            if neighbour.getVisited() != True:
                cycleVertices = self._cycleDFS(neighbour, vertex, path)
                if cycleVertices != None:
                    return cycleVertices
                
            #cycle detected, record the cycle vertices
            elif neighbour != parent:
                return self._extractCycleVertices(path, neighbour)

        path.removeLast()

        return None


    #extract the cycle vertices from the path
    def _extractCycleVertices(self, path, cycleStartVertex):

        cycleVertices = linkedList()

        #find the cycle start vertex in the path
        current = path.head
        while current != None and current.value != cycleStartVertex:
            current = current.next

        #record the cycle
        while current != None:
            cycleVertices.insertLast(current.value)
            current = current.next

        #close the cycle
        cycleVertices.insertLast(cycleStartVertex)

        return cycleVertices


    """ Dijkstra's Algorithm:
    STEPS:
        1. reset all weights, previous 
        2. set start vertex distance to 0
        3. extract unvisited vertex with smallest distance 
            - mark it as visited
            - relax all its edges 
            - repeat until all vertices are visited
    """
    def dijkstra(self, startLabel):

        self._resetAllTraversalStates()

        startVertex = self.getVertex(startLabel)
        startVertex.setDistance(0)

        currentVertex = self._pickClosestUnvisitedVertex()
        while currentVertex != None:
            currentVertex.setVisited()
            
            #relax edges
            adjacent = currentVertex.getAdjacent()
            adjCurrent = adjacent.head
            while adjCurrent != None:
                edge = adjCurrent.value
                neighbour = edge.getNeighbour()
                weight = edge.getWeight()

                if neighbour.getVisited() != True:
                    newDistance = currentVertex.getDistance() + weight

                    if newDistance < neighbour.getDistance():
                        neighbour.setDistance(newDistance)
                        neighbour.setPrevious(currentVertex)

                adjCurrent = adjCurrent.next

            currentVertex = self._pickClosestUnvisitedVertex()

    #helper for Dijkstra's
    #scan unvisited vertices and return none if vertex is unreachable 
    def _pickClosestUnvisitedVertex(self):

        closestVertex = None
        closestDistance = float('inf')

        current = self.vertices.head
        while current != None:

            vertex = current.value

            if vertex.getVisited() != True and vertex.getDistance() < closestDistance:
                closestVertex = vertex
                closestDistance = vertex.getDistance()

            current = current.next

        return closestVertex
    

    #Shortest Path Retrieval
    """
    1. Run Dijkstra's algorithm 
    2. walk back and recod the path
    3. return path as list of vertices, total distance
        - if unreachable, return empty list and infinity
    """
    def getShortestPath(self, startLabel, endLabel):

        self.dijkstra(startLabel)

        startVertex = self.getVertex(startLabel)
        endVertex = self.getVertex(endLabel)

        #check if end vertex is unreachable
        if endVertex.getDistance() == float('inf'):
            return linkedList(), float('inf')

        
        path = linkedList()
        currentVertex = endVertex
        while currentVertex != None:
            path.insertFirst(currentVertex)
            currentVertex = currentVertex.getPrevious()

        return path, endVertex.getDistance()


    #-------------------Display Helpers-------------------#

    #display the graph as an adjacency list
    def displayAsList(self):
        
        #table header
        print(f"{'Vertex(Label)':<15}  -->    {'[ (Neighbor, Weight), ... ]'}")
        print("-" * 80)



        current = self.vertices.head
        while current != None:
            vertex = current.value
            print(f"{vertex.getLabel():<15} -->     ", end="")

            adjacent = vertex.getAdjacent()
            adjCurrent = adjacent.head

            while adjCurrent != None:
                edge = adjCurrent.value
                neighbour = edge.getNeighbour()
                weight = edge.getWeight()

                print(f"( {neighbour.getLabel()}, {weight} )", end="  ")

                adjCurrent = adjCurrent.next
                
            print()

            current = current.next

    #display the vertices grouped by BFS levels
    def displayBFSLevels(self, levels):

        levelNum = 0
        OuterCurrentLevel = levels.head

        while OuterCurrentLevel != None:
            levelList = OuterCurrentLevel.value
            line = "Level " + str(levelNum) + ": "

            innerCurrent = levelList.head
            flag = True

            while innerCurrent != None:
                if flag != True:
                    line += ", "
                line += innerCurrent.value.getLabel()
                flag = False
                innerCurrent = innerCurrent.next

            print(line)
            levelNum += 1
            OuterCurrentLevel = OuterCurrentLevel.next


    #display the cycle vertices detected by DFS
    def displayDFSCycle(self, cycle):
        if cycle.getCount() == 0:
            print("No cycle detected.")
            return

        line = "Cycle detected: "
        current = cycle.head
        flag = True
        while current != None:
            if flag != True:
                line += " -> "
            line += current.value.getLabel()
            flag = False
            current = current.next
        print(line)


    #Display the shortest path and total time
    def displayShortestPath(self, path, Distance):

        if Distance == float('inf') or path.getCount() == 0:
            print("No path found.")
            return

        line = "Shortest Path: "
        current = path.head
        flag = True

        while current != None:
            if flag != True:
                line += " -> "
            line += current.value.getLabel()
            flag = False
            current = current.next

        line += f" (Total Time: {Distance})"
        print(line)




# Helper Class: To pairs a vertex with its BFS level
class _LevelEntry:
    def __init__(self, vertex, level):
        self.vertex = vertex
        self.level = level
 
    def getVertex(self):
        return self.vertex
 
    def getLevel(self):
        return self.level