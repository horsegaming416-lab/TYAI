import heapq

def best_first_search(graph, start, goal):
    open_set = [(0, start)]          # priority queue (priority, node)
    open_set_nodes = {start}         # set to track what's in the queue
    closed_set = set()
    parents = {start: None}

    while open_set:
        current_priority, current_node = heapq.heappop(open_set)
        open_set_nodes.remove(current_node)

        # Goal reached → reconstruct path
        if current_node == goal:
            path = []
            while current_node is not None:
                path.append(current_node)
                current_node = parents[current_node]
            return path[::-1]

        closed_set.add(current_node)

        for neighbor, _ in graph[current_node].items():
            if neighbor in closed_set:
                continue
            if neighbor not in open_set_nodes:
                priority = heuristic(neighbor, goal)   # only heuristic, greedy
                heapq.heappush(open_set, (priority, neighbor))
                open_set_nodes.add(neighbor)
                parents[neighbor] = current_node

    return None   # if no path exists


# Example graph
graph = {
    'A': {'B': 5, 'C': 2},
    'B': {'A': 5, 'D': 1},
    'C': {'A': 2, 'D': 6},
    'D': {'B': 1, 'C': 6, 'E': 3},
    'E': {'D': 3, 'F': 8},
    'F': {'E': 8},
}

# Example heuristic (for now dummy = always 0, works like uniform-cost)
def heuristic(node, goal):
    return 0

# Run Best First Search
start_node = 'A'
goal_node = 'F'
path = best_first_search(graph, start_node, goal_node)

if path:
    print("Path found:", " -> ".join(path))
else:
    print("No path found.")
