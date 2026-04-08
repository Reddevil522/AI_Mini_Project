import heapq
import time

class AStar:
    """
    A* algorithm implementation (informed search).
    Utilizes g(n) + h(n).
    """
    def __init__(self, graph):
        self.graph = graph

    def search(self, start_node, goal_node):
        """
        Performs A* search and returns path, cost, nodes explored, and execution time.
        """
        start_time = time.perf_counter()
        
        # Priority queue structure: (f_score, current_node, path, g_score)
        # f(n) = g(n) + h(n)
        open_set = []
        heapq.heappush(open_set, (self.graph.get_heuristic(start_node), start_node, [start_node], 0))
        
        visited = {} # node -> best_g_score
        explored_nodes = []
        
        while open_set:
            f_score, current_node, path, g_score = heapq.heappop(open_set)
            
            if current_node == goal_node:
                end_time = time.perf_counter()
                return {
                    "path": path,
                    "explored_nodes": explored_nodes,
                    "execution_time": round(end_time - start_time, 6),
                    "cost": g_score
                }
            
            # If we already found a cheaper path to this node, skip
            if current_node in visited and visited[current_node] <= g_score:
                continue
            
            visited[current_node] = g_score
            explored_nodes.append(current_node)
            
            for neighbor in self.graph.get_neighbors(current_node):
                edge_cost = self.graph.get_edge_cost(current_node, neighbor)
                new_g_score = g_score + edge_cost
                
                # If we haven't visited neighbor OR found a better g_score
                if neighbor not in visited or visited[neighbor] > new_g_score:
                    h_score = self.graph.get_heuristic(neighbor)
                    new_f_score = new_g_score + h_score
                    
                    new_path = list(path)
                    new_path.append(neighbor)
                    heapq.heappush(open_set, (new_f_score, neighbor, new_path, new_g_score))
        
        # If no path found
        end_time = time.perf_counter()
        return {
            "path": None,
            "explored_nodes": explored_nodes,
            "execution_time": round(end_time - start_time, 6),
            "cost": float('inf')
        }
