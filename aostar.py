graph = {
    'A': [[('B', 1), ('C', 1)]],   # AND node
    'B': [[('D', 1)], [('E', 1)]], # OR node
    'C': [[('F', 1)]],
    'D': [],
    'E': [],
    'F': []
}

H = {'A': 10, 'B': 4, 'C': 2, 'D': 0, 'E': 0, 'F': 0}

def ao_star(node):
    if not graph[node]:
        return H[node]

    min_cost = float('inf')

    for option in graph[node]:
        cost = 0
        for child, edge in option:
            cost += edge + ao_star(child)
        min_cost = min(min_cost, cost)

    H[node] = min_cost
    return H[node]

print("Optimal Cost:", ao_star('A'))
print("Updated Heuristics:", H)