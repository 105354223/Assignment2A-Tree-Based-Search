import sys

def dfs(Origin, Destinations, edges):

    Stack = [[Origin]]
    Visited = set()
    Nodes_Created = 1

    while Stack:
        path = Stack.pop()
        current = path[-1]

        if current in Destinations:
            return (current, path, Nodes_Created)

        if current in Visited:
            continue

        Visited.add(current)

        if current not in edges:
            continue

        for neighbor in sorted(edges[current].keys()):
            if neighbor is not Visited:
                new_path = path + [neighbor]
                Stack.append(new_path)
                Nodes_Created += 1

    return None, [], Nodes_Created