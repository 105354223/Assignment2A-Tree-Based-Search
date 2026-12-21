import heapq
import math

def heuristic(node, Node, Destinations, weight=1.0):
    x, y = Node[node]
    best = float('inf')
    for d in Destinations:
        dx, dy = Node[d]
        dist = math.sqrt((x - dx)**2 + (y - dy)**2)
        if dist < best:
            best = dist
    return best * weight

def astar(Origin, Destinations, Node, Edges):
    
    h_Origin = heuristic(Origin, Node, Destinations)

    frontier = []
    heapq.heappush(frontier, (h_Origin, Origin, [Origin], 0))

    Visited = {}
    Nodes_Created = 1

    while frontier:
        f_Current, Current, Path, g = heapq.heappop(frontier)

        if Current in Destinations:
            return Current, Path, Nodes_Created

        if Current in Visited and Visited[Current] <= g:
            continue

        Visited[Current] = g

        if Current not in Edges:
            continue

        for Neighbor in sorted(Edges[Current].keys()):
            h_Neighbor = heuristic(Neighbor, Node, Destinations, weight=0)
            new_path = Path + [Neighbor]
            new_g = g + Edges[Current][Neighbor]
            new_f = new_g + h_Neighbor

            if Neighbor not in Visited or new_g < Visited[Neighbor]:
                heapq.heappush(frontier, (new_f, Neighbor, new_path, new_g))
                Nodes_Created += 1

    return(None, [], Nodes_Created)