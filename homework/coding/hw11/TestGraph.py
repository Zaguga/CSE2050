import unittest
from Graph import Graph, AdjacencySetGraph, EdgeSetGraph

class GraphTestFactory:

    '''setup factory'''
    def setUp(self):
        self.graph_classes = [AdjacencySetGraph, EdgeSetGraph]
    def make_graph(self, V=None, E=None):
        return [graph_class(V,E) for graph_class in self.graph_classes]
    
    def test_construction(self):
        for graph in self.make_graph():
            graph.add_vertex(1)
            graph.add_vertex(2)
            graph.add_edge((1,2))
            self.assertEqual(set(graph.nbrs(1)), {2})
            self.assertEqual(set(graph.nbrs(2)), {1})

    def test_is_connected_simple(self):
        V = {1,2,3,4}
        E = {(1,2), (2,3)}
        for graph in self.make_graph(V,E):
            self.assertTrue(graph.is_connected(1,2))
            self.assertTrue(graph.is_connected(1,3))
            self.assertFalse(graph.is_connected(1,4))

    def test_is_connected_cycle(self):
        V = {1,2,3,4}
        E = {(1,2), (2,3), (3,3)}
        for graph in self.make_graph(V,E):
            self.assertTrue(graph.is_connected(1,2))
            self.assertTrue(graph.is_connected(1,3))
            self.assertTrue(graph.is_connected(3,3)) #not sure if this is correct, but it is a cycle
            self.assertFalse(graph.is_connected(1,4))

    def test_bfs(self): #fixed hopefully
        V = {1, 2, 3, 4}
        E = {(1, 2), (2, 3), (3, 4)}
        expected_dist = {1: 0, 2: 1, 3: 2, 4: 3}
        for graph in self.make_graph(V, E):
            tree = graph.bfs(1)
            dist = {}
            for node in tree:
                steps = 0
                curr = node
                while tree[curr] is not None:
                    curr = tree[curr]
                    steps += 1
                dist[node] = steps
            self.assertEqual(dist, expected_dist)

    def test_shortest_path(self):
        V = {1, 2, 3, 4}
        E = {(1, 2), (2, 3), (3, 4)}
        for graph in self.make_graph(V, E):
            self.assertEqual(graph.shortest_path(1, 4), [1, 2, 3, 4])
            self.assertIsNone(graph.shortest_path(1, 5))

    def test_count_trees(self):
        V = {1, 2, 3, 4}
        E = {(1, 2), (3, 4)}
        for graph in self.make_graph(V, E):
            trees, count = graph.count_trees()
            self.assertEqual(count, 2)

class TestGraphInit(unittest.TestCase):
    def test_graph_init(self):
        with self.assertRaises(NotImplementedError):
            Graph()
        
class TestAdjacency(GraphTestFactory, unittest.TestCase):
    def setUp(self):
        self.graph_classes = [AdjacencySetGraph]

class TestEdge(GraphTestFactory, unittest.TestCase):
    def setUp(self):
        self.graph_classes = [EdgeSetGraph]

unittest.main()