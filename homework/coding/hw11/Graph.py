import queue
class Graph:
    def __init__(self, V=None, E=None):
        '''Raises NotImplementedError when trying to initialize a graph through graph and not ASG or ESG'''
        raise NotImplementedError("Used for common functionality not initialization")
    def is_connected(self, v1, v2):
        '''checks if a path exists between v1 and v2'''
        return v2 in self.bfs(v1)
    def bfs(self, v):
        '''returns the tree after bfs traversal'''
        q = queue.Queue()
        q.put((None, v))        # (parent, node)
        tree = {}                   # child → parent
        visited = set()
        while not q.empty():
            parent, node = q.get()
            if node not in visited:
                visited.add(node)
                tree[node] = parent
                for nbr in self.nbrs(node):
                    if nbr not in visited:
                        q.put((node, nbr))
        return tree
    def shortest_path(self, v1, v2):
        '''returned the shortest path from v1 to v2'''
        tree = self.bfs(v1) #guarantee shortest path
        path = []
        if v2 not in tree:
            return None
        while v2 is not None: #backtracking to get path from point v2 to root
            path.insert(0,v2)
            v2 = tree[v2]
        return path
    def count_trees(self):
        '''returns each tree and number of trees in graph'''
        visited = set()
        forest = []
        for v in self:
            if v not in visited:
                tree = self.bfs(v)
                forest.append(tree)
                visited.update(tree.keys())
        return forest, len(forest)


class AdjacencySetGraph(Graph):
    def __init__(self, V=None, E=None): 
        '''initialized the graph with a adjacency set//dictionary of sets'''
        self.V = set()
        self.adj = {}
        if V is not None:
            for v in V:
                self.add_vertex(v)
        if E is not None:
            for e in E:
                self.add_edge(e)
    def __iter__(self):
        '''iterates through the vertices of the graph'''
        return iter(self.V)
    def add_vertex(self, v):
        '''adds a vertex to the graph'''
        if v not in self.adj:
            self.adj[v] = set()
        self.V.add(v) #is a set so no duplicates anyways, no check required
    def add_edge(self, e: tuple): 
        '''add an edge to the graph'''
        v1, v2 = e #unpack the tuple
        self.adj[v1].add(v2)
        self.adj[v2].add(v1)
    def nbrs(self, v):
        '''returns the neighbors of a vertex, returns an empty set if vertex DNE'''
        return iter(self.adj.get(v, set()))


class EdgeSetGraph(Graph):#set of tuples
    def __init__(self, V=None, E=None):
        '''initializes the graph with an ES'''
        self.V = set()
        self.E = set()
        if V is not None:
            for v in V:
                self.add_vertex(v)
        if E is not None:
            for e in E:
                self.add_edge(e)
    def __iter__(self):
        '''iterates through the vertices of the graph'''
        return iter(self.V)
    def add_vertex(self, v):
        '''simply adds a vertex to the graph'''
        self.V.add(v)#no check needed bc its a set
    def add_edge(self, e: tuple): 
        '''adds an edge to the graph'''
        v1, v2 = e #unpack the tuple
        self.E.add((v1, v2))
        self.E.add((v2, v1))
    def nbrs(self, v): 
        '''returns the iterator of the neightbors of a given vertex in ES'''
        neighbors = set()
        for v1, v2 in self.E:
            if v == v1 or v ==v2:
                if v1 != v: #meaning v == v2
                    neighbors.add(v1)
                if v2 != v: #meaning v == v1
                    neighbors.add(v2)
        return iter(neighbors)

    
