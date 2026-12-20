import sys

def bfs(Origin, Destinations, edges):

    Stack = [[Origin]]
    Visited = set()
    Nodes_Created = 1

    while Stack:
        path = Stack.pop(0)
        current = path[-1]

        if current in Destinations:
            return (current, path, Nodes_Created)

        if current in Visited:
            continue

        Visited.add(current)

        if current not in edges:
            continue

        for neighbor in sorted(edges[current].keys()):
            if neighbor not in Visited:
                new_path = path + [neighbor]
                Stack.append(new_path)
                Nodes_Created += 1

    return None, [], Nodes_Created