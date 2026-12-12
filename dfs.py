import math

def txt_parse(filename):
    Node = {}
    Edges = {}
    Origin = None
    Destinations = []

    with open("problem.txt", "r") as f:
        Mode = None

        lines = f.readlines()

        for line in lines:
            line = line.strip()
            if line == "Nodes":
                Mode == Node
            elif line == "Edges":
                Mode == Edges
            elif line == "Oirign":
                Mode == Origin
            elif line == "Destination":
                Mode == Destinations

        if Mode == Node:
            node_id, coordinate = line.split(":")
            node_id.strip()
            coordinate.strip("()")
            x, y = coordinate.split(",")
            int(x), int(y)
            Node = node_id, x, y
        
        if Mode == Edges:
            edge_nodes, cost = line.split(":")
            cost.strip()
            edge_nodes.strip("()")
            edge_nodes.split(",")
