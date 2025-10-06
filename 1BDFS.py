# Graph definition
graph = {
    'Kalyan': ['Ambernath', 'Thane'],
    'Ambernath': ['Kalyan', 'Badlapur'],
    'Thane': ['Kalyan', 'Dadar'],
    'Badlapur': ['Ambernath', 'Dadar'],
    'Dadar': ['Badlapur', 'Thane']
}

# DFS Function
def dfs(graph, current, goal, visited, path):
    path.append(current)
    visited.add(current)

    if current == goal:
        return True

    neighbors = graph.get(current, [])
    for neighbor in neighbors:
        if neighbor not in visited:
            if dfs(graph, neighbor, goal, visited, path):
                return True
            # backtrack only if this path didn't work
            path.pop()

    return False

# Test the DFS algorithm
start_city = 'Kalyan'
goal_city = 'Dadar'
visited = set()
path = []

if dfs(graph, start_city, goal_city, visited, path):
    print(f"Path from {start_city} to {goal_city}:")
    print(" -> ".join(path))
else:
    print(f"No path found from {start_city} to {goal_city}.")
