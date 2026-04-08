class TrafficGraph:
    """
    Represents the city traffic graph with nodes, edges, and base distances.
    """
    def __init__(self):
        # Base graph as specified: Node -> List of (neighbor, distance)
        self.base_graph = {
    'A': [('B', 2), ('C', 5), ('G', 6)],
    'B': [('D', 4), ('E', 10)],
    'C': [('E', 3), ('H', 7)],
    'D': [('F', 11)],
    'E': [('F', 2), ('I', 4)],
    'F': [('J', 3)],
    'G': [('H', 2)],
    'H': [('I', 1)],
    'I': [('J', 2)],
    'J': []
}
        
        # Heuristic values (h(n)) for A* (admissible & consistent)
        self.heuristic = {
    'A': 12, 'B': 10, 'C': 8, 'D': 9, 'E': 5,
    'F': 3, 'G': 9, 'H': 6, 'I': 2, 'J': 0
}
        # Dynamic edge costs: (u, v) -> cost
        self.edge_costs = {}
        self.reset_traffic()

    def reset_traffic(self):
        """Resets all edge costs to their base distances."""
        for u, neighbors in self.base_graph.items():
            for v, dist in neighbors:
                self.edge_costs[(u, v)] = float(dist)

    def get_neighbors(self, node):
        """Returns a list of neighbors for a given node."""
        return [v for v, _ in self.base_graph.get(node, [])]

    def get_edge_cost(self, u, v):
        """Returns the current cost (distance + traffic) of an edge."""
        return self.edge_costs.get((u, v), float('inf'))

    def update_edge_cost(self, u, v, new_cost):
        """Updates the cost of a specific edge."""
        if (u, v) in self.edge_costs:
            self.edge_costs[(u, v)] = new_cost

    def get_heuristic(self, node):
        """Returns the heuristic value for a node."""
        return self.heuristic.get(node, 0)

    def get_all_nodes(self):
        """Returns all nodes in the graph."""
        return list(self.heuristic.keys())
    
    def get_all_edges(self):
        """Returns all edges and their current costs."""
        return [(u, v, cost) for (u, v), cost in self.edge_costs.items()]
