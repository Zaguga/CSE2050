class Graph_ES:
    """Graph class"""
    def __init__(self, V: set, E: set): #good
        """Initializes a graph with vertices V and edges E"""
        self.V = V
        self.E = E
    
    def __len__(self): #good
        """Returns the number of vertices in the graph"""
        return len(self.V)
    
    def __iter__(self): #good
        """Returns an iterator over the vertices in the graph"""
        return iter(self.V)

    def add_vertex(self, v): #good
        """Adds a vertex to the graph"""
        self.V.add(v)

    def remove_vertex(self, v): #good
        """Removes a vertex from the graph"""
        if v in self.V:
            self.V.remove(v)
        else:
            raise KeyError(f"{v} not in graph")
        
    def add_edge(self, e): #good
        """Adds an edge to the graph"""
        self.E.add(e)

    def remove_edge(self, e): #good
        """Removes an edge from the graph"""
        if e in self.E:
            self.E.remove(e)
        else:
            raise KeyError(f"{e} not in graph") 

    def _neighbors(self, v): #good
        """Returns the neighbors of a vertex"""
        neighbors = set()
        for e in self.E:
            if e[0] == v:
                neighbors.add(e[1])
        return neighbors
        
        

class Graph_AS:
    """Graph class using an edge set representation"""
    def __init__(self, V:set, E: dict): #good
        self.V = V
        self.E = dict()
        for e in E:
            self.add_edge(e)
    
    def __len__(self): #good
        """Returns the number of vertices in the graph"""
        return len(self.V)
    
    def __iter__(self): #good
        """Returns an iterator over the vertices in the graph"""
        return iter(self.V)

    def add_vertex(self, v): #good
        """Adds a vertex to the graph"""
        self.V.add(v)

    def remove_vertex(self, v): #good
        """Removes a vertex from the graph"""
        if v in self.V:
            self.V.remove(v)
        else:
            raise KeyError(f"{v} not in graph")
        
    def add_edge(self, e): #good
        """Adds an edge to the graph"""
        a,b = e
        if a not in self.E:
            self.E[a] = {b}
        else:
            self.E[a].add(b)

    def remove_edge(self, e): #good
        """Removes an edge from the graph"""
        a, b = e
        if b not in self.E[a]:
            raise KeyError(f"{e} not in graph") 
        self.E[a].remove(b)
        if len(self.E[a]) == 0:
            del self.E[a]

    def _neighbors(self, v): #good
        """Returns the neighbors of a vertex"""
        return iter(self.E[v])
        