#Author: Nur Majid
#Date: 2026-05-30
#Description: This module serves as a test harness for the DSAGraph class, allowing users to interact with the graph through a command-line interface. The test harness provides a menu of options for adding and deleting vertices and edges, searching for vertices and edges, displaying the graph as an adjacency list, performing breadth-first search (BFS) to display levels of vertices, performing depth-first search (DFS) to detect cycles, and finding the shortest path between two vertices using Dijkstra's algorithm. The test harness also includes functionality to load a graph from a CSV file containing edge data, which can be used to quickly set up a graph for testing purposes. The DSAGraph is used by the Dispatcher to model the road network and perform operations such as finding the shortest paths between locations for pickup requests.



"""
Interactive Menu Test Harness for DSAGraph
Options:
- Load a CSV of edges into a graph (first 20 edges)
- Display graph as adjacency list
- Add vertex, add edge, delete vertex, delete edge 
- Search: hasVertex, isAdjacent, edge weight
- BFS from vertex (output: levels)
- DFS from vertex (output: cycle members)
"""

import sys
from DSAGraph import DSAGraph



#Helper functions
def doBFS(graph):
    if graph.getVertexCount() == 0:
        print("ERROR: graph is empty")
        return
    startLabel = input("Start vertex: ").strip()
    try:
        levels = graph.BFS(startLabel)
        graph.displayBFSLevels(levels)
        # Help the user spot unreachable vertices (isolated nodes etc.)
        reached = 0
        outer = levels.head
        while outer is not None:
            reached = reached + outer.value.getCount()
            outer = outer.next
        total = graph.getVertexCount()
        if reached < total:
            print(f"\t*{str(total - reached)} vertex UNREACHABLE from '{startLabel}'")
    except Exception as e:
        print("ERROR: " + str(e))


def doDFS(graph):
    if graph.getVertexCount() == 0:
        print("ERROR: graph is empty")
        return
    startLabel = input("Start vertex: ").strip()
    try:
        cycle = graph.DFS(startLabel)
        graph.displayDFSCycle(cycle)
    except Exception as e:
        print("ERROR: " + str(e))


def doDijkstra(graph):
    if graph.getVertexCount() == 0:
        print("ERROR: graph is empty")
        return
    startLabel = input("Start vertex: ").strip()
    endLabel = input("End vertex: ").strip()
    try:
        path, distance = graph.getShortestPath(startLabel, endLabel)
        graph.displayShortestPath(path, distance)
    except Exception as e:
        print("ERROR: " + str(e))



#menu
def printMenu():
    print()
    print("=" * 50)
    print("Graph - Test Harness")
    print("=" * 50)
    print(" 1. Add vertex")
    print(" 2. Add edge")
    print(" 3. Delete vertex")
    print(" 4. Delete edge")
    print(" 5. Search options")
    print(" 6. Display as adjacency list")
    print(" 7. BFS by Level")
    print(" 8. DFS Cycle Detection")
    print(" 9. Dijkstra Shortest Path")
    print(" 0. Exit")

#CSV loader
#skip header, load first 20 edges only
def loadGraphFromCSV(graph, path):

    f = open(path, "r")
    rawLines = f.readlines()
    f.close()

    edgesLoaded = 0
    verticesAdded = 0
    lineNum = 0
    maxEdges = 20

    while lineNum < len(rawLines) and edgesLoaded < maxEdges:

        line = rawLines[lineNum].strip()

        if line != "":
            parts = line.split(",")

            if len(parts) >= 3:
                #Detect header
                try:
                    weight = int(parts[2].strip())
                except ValueError:
                    lineNum = lineNum + 1
                    continue        

                fromVertex = parts[0].strip()
                toVertex = parts[1].strip()

                if graph.hasVertex(fromVertex) == False:
                    graph.addVertex(fromVertex)
                    verticesAdded = verticesAdded + 1

                if graph.hasVertex(toVertex) == False:
                    graph.addVertex(toVertex)
                    verticesAdded = verticesAdded + 1

                try:
                    graph.addEdge(fromVertex, toVertex, weight)
                    edgesLoaded = edgesLoaded + 1
                except Exception as e:
                    print("Error adding edge: " + str(e))

        lineNum = lineNum + 1

    print("Loaded " + str(edgesLoaded) + " edges and " + str(verticesAdded) + " vertices.")


#menue options handler
def handleMenuOption(graph, option):

    if option == "1":
        label = input("Enter vertex label: ")
        value = input("Enter vertex value: ")
        try:
            graph.addVertex(label, value)
            print("Vertex added.")
        except Exception as e:
            print("Error adding vertex: " + str(e))

    elif option == "2":
        fromVertex = input("Enter from vertex label: ")
        toVertex = input("Enter to vertex label: ")
        weightStr = input("Enter edge weight (integer): ")
        try:
            weight = int(weightStr)
            graph.addEdge(fromVertex, toVertex, weight)
            print("Edge added.")
        except ValueError:
            print("Invalid weight. Please enter an integer.")
        except Exception as e:
            print("Error adding edge: " + str(e))

    elif option == "3":
        label = input("Enter vertex label to delete: ")
        try:
            graph.deleteVertex(label)
            print("Vertex deleted.")
        except Exception as e:
            print("Error deleting vertex: " + str(e))

    elif option == "4":
        fromVertex = input("Enter from vertex label: ")
        toVertex = input("Enter to vertex label: ")
        try:
            graph.deleteEdge(fromVertex, toVertex)
            print("Edge deleted.")
        except Exception as e:
            print("Error deleting edge: " + str(e))

    elif option == "5":
        searchOption = input("Search for (5.1) hasVertex, (5.2) isAdjacent, (5.3) edge weight: ")

        if searchOption == "5.1":
            label = input("Enter vertex label to search for: ")
            if graph.hasVertex(label):
                print("Graph has vertex '" + label + "'.")
            else:
                print("Graph does not have vertex '" + label + "'.")

        elif searchOption == "5.2":
            fromVertex = input("Enter from vertex label: ")
            toVertex = input("Enter to vertex label: ")
            if graph.isAdjacent(fromVertex, toVertex):
                print("'" + fromVertex + "' is adjacent to '" + toVertex + "'.")
            else:
                print("'" + fromVertex + "' is not adjacent to '" + toVertex + "'. ")

        elif searchOption == "5.3":
            fromVertex = input("Enter from vertex label: ")
            toVertex = input("Enter to vertex label: ")
            try:
                weight = graph.getEdgeWeight(fromVertex, toVertex)
                print("Edge weight from '" + fromVertex + "' to '" + toVertex + "' is " + str(weight) + ".")
            except Exception as e:
                print("Error getting edge weight: " + str(e))

    elif option == "6":
        print("\n\t\t\tADJACENCY LIST\n")
        if graph.getVertexCount() == 0:
            print("(empty graph)")
        else:
            graph.displayAsList()

    elif option == "7":
        doBFS(graph)

    elif option == "8":
        doDFS(graph)

    elif option == "9":
        doDijkstra(graph)

    elif option == "0":
        print("Exiting program.")
        sys.exit()

    else:
        print("Invalid option. Please enter a number from the menu.")



#main
def main():
    graph = DSAGraph()

    # Optional startup load - user can skip to start with empty graph.
    autoLoad = input("Load CSV at startup? [y/N]: ").strip().lower()
    if autoLoad == "y":
        path = input("Enter CSV file path: ").strip()
        try:
            loadGraphFromCSV(graph, path)
            print("Graph loaded successfully.\n\n")
            print("\t\t\tADJACENCY LIST\n\n")
            if graph.getVertexCount() == 0:
                print("(empty graph)")
            else:
                graph.displayAsList()
        except FileNotFoundError:
            print("ERROR: file not found: " + path)
            print("(Continuing with empty graph - use menu option 1 to load)")
        except Exception as e:
            print("Load error: " + str(e))


    while True:
        printMenu()
        option = input("Enter your choice: ").strip()
        handleMenuOption(graph, option)
    

if __name__ == "__main__":
    main()