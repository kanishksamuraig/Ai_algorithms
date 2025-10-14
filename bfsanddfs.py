from collections import deque

def bfs(graph, start_node):
    num_vertices = len(graph)
    # A list to keep track of visited vertices to avoid cycles
    visited = [False] * num_vertices
    # A queue for the BFS algorithm
    queue = deque()
    # The final traversal path
    traversal_path = []

    # Mark the start_node as visited and add it to the queue
    visited[start_node] = True
    queue.append(start_node)

    while queue:
        # Dequeue a vertex from the front of the queue
        current_node = queue.popleft()
        traversal_path.append(current_node)
        for neighbor in range(num_vertices):
            if graph[current_node][neighbor] == 1 and not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)
    
    return traversal_path
def dfs(graph, start_node):
    num_vertices = len(graph)
    visited = [False] * num_vertices
    traversal_path = []

    # A helper recursive function for DFS
    def _dfs_recursive(node):
        # Mark the current node as visited and add to the path
        visited[node] = True
        traversal_path.append(node)

        # Recur for all adjacent vertices that have not been visited
        for neighbor in range(num_vertices):
            if graph[node][neighbor] == 1 and not visited[neighbor]:
                _dfs_recursive(neighbor)

    _dfs_recursive(start_node)
    return traversal_path
# Let's define a sample graph with 6 vertices using an adjacency matrix
#       0  1  2  3  4  5
#    --------------------
# 0 | [ 0, 1, 1, 0, 0, 0 ]
# 1 | [ 1, 0, 0, 1, 1, 0 ]
# 2 | [ 1, 0, 0, 0, 0, 1 ]
# 3 | [ 0, 1, 0, 0, 0, 0 ]
# 4 | [ 0, 1, 0, 0, 0, 0 ]
# 5 | [ 0, 0, 1, 0, 0, 0 ]

sample_graph = [
    [0, 1, 1, 0, 0, 0],
    [1, 0, 0, 1, 1, 0],
    [1, 0, 0, 0, 0, 1],
    [0, 1, 0, 0, 0, 0],
    [0, 1, 0, 0, 0, 0],
    [0, 0, 1, 0, 0, 0]
]

start_vertex = 0

# --- Perform BFS ---
print("BFS Traversal:")
bfs_path = bfs(sample_graph, start_vertex)
print(bfs_path)  # Expected Output: [0, 1, 2, 3, 4, 5]

print("\n" + "="*20 + "\n")

# --- Perform DFS ---
print("DFS Traversal:")
dfs_path = dfs(sample_graph, start_vertex)
print(dfs_path)  # Expected Output: [0, 1, 3, 4, 2, 5]