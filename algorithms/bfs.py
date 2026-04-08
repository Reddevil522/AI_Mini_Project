from collections import deque
import time

class BFS:
    """
    BFS algorithm implementation (uninformed search, ignores weights).
    """
    def __init__(self, graph):
        self.graph = graph

    def search(self, start_node, goal_node):
        """
        Performs BFS search and returns path, explored nodes, and execution time.
        """
        start_time = time.perf_counter()
        
        # Priority: queue-based traversal
        queue = deque([(start_node, [start_node])])
        visited = set()
        explored_nodes = []
        
        while queue:
            current_node, path = queue.popleft()
            
            if current_node == goal_node:
                end_time = time.perf_counter()
                return {
                    "path": path,
                    "explored_nodes": explored_nodes,
                    "execution_time": round(end_time - start_time, 6),
                    "cost": self._calculate_path_cost(path)
                }
            
            if current_node not in visited:
                visited.add(current_node)
                explored_nodes.append(current_node)
                
                for neighbor in self.graph.get_neighbors(current_node):
                    if neighbor not in visited:
                        new_path = list(path)
                        new_path.append(neighbor)
                        queue.append((neighbor, new_path))
        
        # If no path found
        end_time = time.perf_counter()
        return {
            "path": None,
            "explored_nodes": explored_nodes,
            "execution_time": round(end_time - start_time, 6),
            "cost": float('inf')
        }

    def _calculate_path_cost(self, path):
        """Calculates total weight of the given path."""
        total_cost = 0
        for i in range(len(path) - 1):
            total_cost += self.graph.get_edge_cost(path[i], path[i+1])
        return round(total_cost, 2)
