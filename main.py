import sys

def txt_parse(filename):
    Node = {}
    Edges = {}
    Origin = None
    Destinations = []

    with open(filename, 'r') as f:
        Mode = None

        lines = f.readlines()

        #print(repr(lines))
        for line in lines:
            line = line.strip()
            if not line:
                continue
            if line == "Nodes:":
                Mode = "Node"
                continue
            elif line == "Edges:":
                Mode = "Edges"
                continue
            elif line == "Origin:":
                Mode = "Origin"
                continue
            elif line == "Destinations:":
                Mode = "Destinations"
                continue

            if Mode == "Node":
                node_id, coordinate = line.split(":")
                #print("NODE_ID:", node_id)
                #print("coordinate:", coordinate)
                node_id = int(node_id.strip())
                coordinate = coordinate.strip().strip("()")
                x, y = coordinate.split(",")
                x, y = int(x), int(y)
                Node[node_id] = x, y
                continue

            elif Mode == "Edges":
                edge_nodes, cost = line.split(":")
                cost = int(cost.strip())
                edge_nodes = edge_nodes.strip().strip("()")
                o, d = edge_nodes.split(",")
                o, d = int(o.strip()), int(d.strip())
                if o not in Edges:
                    Edges[o] = {}
                Edges[o][d] = cost
                continue

            elif Mode == "Origin":
                Origin = int(line.strip())
                continue

            elif Mode == "Destinations":
                Destinations = [int(n.strip()) for n in line.split(";")]
            
    print("NODES:", Node)
    print("EDGES:", Edges)
    print("ORIGIN:", Origin)
    print("DESTINATION:", Destinations)


def main():

    #sys.argv[0]
    filename = sys.argv[1]

    txt_parse(filename)

if __name__ == "__main__":
    main()