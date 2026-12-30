def dfs(graph, start_node, end_node):
    stack = [start_node]
    visited = {start_node}

    print("initialization done",start_node)
    
    while stack:
        current = stack.pop()
        
        print(current,end="=>")

        if current == end_node:
            print("reached the end")
            return True
        for n in graph[current]:
            if n not in visited:
                visited.add(n)
                stack.append(n)
    print("number not found")
        
    return False

my_graph = {
    'a' :  ['b','c'],
    'b': ['c','d'],
    'c':['d'],
    'd':[]
}

dfs(my_graph, start_node = 'a', end_node='c')
