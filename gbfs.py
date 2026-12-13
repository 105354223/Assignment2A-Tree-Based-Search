import heapq
import math

def heuristic(node, Node, Destinations):
    x, y = Node[node]
    best = float('inf')
    for d in Destinations:
        dx, dy = Node[d]
        dist = math.sqrt((x - dx)**2 + (y - dy)**2)
        if dist < best:
            best = dist
        return best

def gbfs(Origin, Destinations, Node, Edges):
    
    h_Origin = heuristic(Origin, Node, Destinations)

    frontier = []
    heapq.heappush(frontier, (h_Origin, Origin, [Origin]))

    Visited = set()
    Nodes_Created = 1

    while frontier:
        h_Current, Current, Path = heapq.heappop(frontier)

        if Current in Destinations:
            return Current, Path, Nodes_Created

        if Current in Visited:
            continue

        Visited.add(Current)

        if Current not in Edges:
            continue

        for Neighbor in sorted(Edges[Current].keys()):
            if Neighbor is not Visited:
                h_neighbor = heuristic(Neighbor, Node, Destinations)
                new_path = Path + [Neighbor]
                heapq.heappush(frontier, (h_neighbor, Neighbor, new_path))
                Nodes_Created += 1

    return(None, [], Nodes_Created)