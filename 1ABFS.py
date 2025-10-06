from collections import deque

graph = {
    'Kalyan': ['Ambernath', 'Thane'],
    'Ambernath': ['Kalyan', 'Badlapur'],
    'Thane': ['Kalyan', 'Dadar'],
    'Badlapur': ['Ambernath', 'Dadar'],
    'Dadar': ['Badlapur', 'Thane']
}

def bfs(graph, start, goal):
    queue = deque()
    visited = set()
    queue.append(start)
    visited.add(start)
    parents = {start: None}

    while queue:
        current = queue.popleft()
        
        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parents[current]
            return path[::-1]  # return reversed path
        
        neighbors = graph.get(current, [])
        for neighbor in neighbors:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)
                parents[neighbor] = current
    
    return None  # this must be outside the while loop

# Example usage
start_city = 'Ambernath'
goal_city = 'Dadar'
path = bfs(graph, start_city, goal_city)

if path:
    print(f"Path from {start_city} to {goal_city}:")
    print(" -> ".join(path))
else:
    print(f"No path found from {start_city} to {goal_city}.")
