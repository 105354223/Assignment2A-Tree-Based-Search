import sys

def txt_parse(filename):
    Node = {}
    Edges = {}
    Origin = None
    Destinations = []

    with open(filename, "r") as f:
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
            o, d = edge_nodes.split(",")
            if o == " ":
                Edges[o]
            Edges[o][d] = cost
            
    print("NODES:", Node)

def main():

    sys.argv[0]
    sys.audit()