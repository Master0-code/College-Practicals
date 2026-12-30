from collections import deque

def easy_bfs_with_end(graph,start_node,end_node):
    queue=deque([start_node])
    visited={start_node}

    print(f"Searching for path from {start_node} to {end_node}")

    while queue:
        current=queue.popleft()
        print(current,end="→")

        if current == end_node:
            print("Goal Found")
            return True

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    print("End node could not be reached.")
    return False




looped_graph={
    'A': ['B','C'],
    'B': ['C'],
    'C': ['A', 'D'],
    'D': []
}

easy_bfs_with_end(looped_graph,start_node='A', end_node='D')
