import heapq

def heuristic(node, goal):
    # Placeholder heuristic (can be improved if coordinates are known)
    return 0

def astar_search(graph, start, goal):
    open_set = [(0, start)]  # (f_score, node)
    closed_set = set()

    g_scores = {node: float('inf') for node in graph}
    g_scores[start] = 0

    parents = {start: None}

    while open_set:
        current_f_score, current_node = heapq.heappop(open_set)

        if current_node in closed_set:
            continue

        if current_node == goal:
            # Reconstruct path
            path = []
            while current_node is not None:
                path.append(current_node)
                current_node = parents[current_node]
            return path[::-1], g_scores[goal]

        closed_set.add(current_node)

        for neighbor, cost in graph[current_node].items():
            tentative_g_score = g_scores[current_node] + cost

            if tentative_g_score < g_scores[neighbor]:
                parents[neighbor] = current_node
                g_scores[neighbor] = tentative_g_score
                f_score = tentative_g_score + heuristic(neighbor, goal)
                heapq.heappush(open_set, (f_score, neighbor))

    return None, float('inf')

# Example usage
graph = {
    'A': {'B': 7, 'C': 4},
    'B': {'A': 7, 'C': 2, 'D': 4},
    'C': {'A': 4, 'B': 2, 'D': 4, 'E': 9},
    'D': {'B': 4, 'C': 4, 'E': 6},  # fixed symmetric cost
    'E': {'C': 9, 'D': 6, 'F': 8},  # fixed symmetric cost
    'F': {'E': 8}
}

start_node = 'A'
goal_node = 'F'
path, cost = astar_search(graph, start_node, goal_node)

if path:
    print("Shortest path:", " -> ".join(path))
    print("Total cost:", cost)
else:
    print("No path found.")
