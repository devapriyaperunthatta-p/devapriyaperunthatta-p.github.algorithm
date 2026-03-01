from collections import defaultdict

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, u, v):
        self.graph[u].append(v)

    def fill_order(self, v, visited, stack):
        visited.add(v)
        for neighbour in self.graph[v]:
            if neighbour not in visited:
                self.fill_order(neighbour, visited, stack)
        stack.append(v)

    def get_transpose(self):
        g = Graph()
        for node in self.graph:
            for neighbour in self.graph[node]:
                g.add_edge(neighbour, node)
        return g

    def dfs(self, v, visited, component):
        visited.add(v)
        component.append(v)
        for neighbour in self.graph[v]:
            if neighbour not in visited:
                self.dfs(neighbour, visited, component)

    def find_sccs(self):
        stack = []
        visited = set()

        for vertex in self.graph:
            if vertex not in visited:
                self.fill_order(vertex, visited, stack)

        transpose = self.get_transpose()
        visited.clear()
        sccs = []

        while stack:
            v = stack.pop()
            if v not in visited:
                component = []
                transpose.dfs(v, visited, component)
                sccs.append(component)

        return sccs

g = Graph()

edges = [
    ('a','b'),
    ('b','d'),
    ('b','c'),
    ('c','a'),
    ('c','e'),
    ('d','c'),
    ('d','e'),
    ('e','f'),
    ('g','e'),
    ('f','g'),
    ('f','d'),
    ('h','f'),
    ('g','h')
]

for u, v in edges:
    g.add_edge(u, v)

vertices = ['a','b','c','d','e','f','g','h']
for v in vertices:
    if v not in g.graph:
        g.graph[v] = []

sccs = g.find_sccs()

print("Strongly Connected Components:\n")
for i, component in enumerate(sccs, 1):
    print(f"SCC {i}: {{{', '.join(sorted(component))}}}")

with open("scc_results.txt", "w") as file:
    file.write("Strongly Connected Components:\n\n")
    for i, component in enumerate(sccs, 1):
        file.write(f"SCC {i}: {{{', '.join(sorted(component))}}}\n")

print("\nResults saved to scc_results.txt")