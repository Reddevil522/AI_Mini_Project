import pandas as pd

class PerformanceComparison:
    """
    Comparison module to summarize BFS vs A* metrics.
    """

    def __init__(self, bfs_result, astar_result):
        self.bfs_result = bfs_result or {}
        self.astar_result = astar_result or {}

    def generate_report(self):
        """Generates a comparison dataframe."""

        # Safe extraction of values
        bfs_path = self.bfs_result.get("path") or []
        astar_path = self.astar_result.get("path") or []

        bfs_cost = self.bfs_result.get("cost", 0)
        astar_cost = self.astar_result.get("cost", 0)

        bfs_nodes = self.bfs_result.get("explored_nodes", [])
        astar_nodes = self.astar_result.get("explored_nodes", [])

        bfs_time = self.bfs_result.get("execution_time", 0)
        astar_time = self.astar_result.get("execution_time", 0)

        # Convert paths safely
        bfs_path_str = " → ".join(map(str, bfs_path)) if bfs_path else "No Path Found"
        astar_path_str = " → ".join(map(str, astar_path)) if astar_path else "No Path Found"

        data = {
            "Metric": [
                "Path",
                "Path Cost",
                "Nodes Explored",
                "Execution Time (s)",
                "Optimality"
            ],
            "BFS (Uninformed)": [
                bfs_path_str,
                bfs_cost,
                len(bfs_nodes),
                bfs_time,
                "Shortest (by steps)"
            ],
            "A* (Informed)": [
                astar_path_str,
                astar_cost,
                len(astar_nodes),
                astar_time,
                "Cheapest (by cost)"
            ]
        }

        return pd.DataFrame(data).set_index("Metric")

    def get_insights(self):
        """Generates summary insights for the algorithms."""

        bfs_nodes = len(self.bfs_result.get("explored_nodes", []))
        astar_nodes = len(self.astar_result.get("explored_nodes", []))

        bfs_cost = self.bfs_result.get("cost", 0)
        astar_cost = self.astar_result.get("cost", 0)

        cost_diff = bfs_cost - astar_cost
        node_diff = bfs_nodes - astar_nodes

        insights = []

        # Cost comparison
        if cost_diff > 0:
            insights.append(f"A* saved {cost_diff} units in cost compared to BFS.")
        elif cost_diff == 0:
            insights.append("Both BFS and A* found paths with equal cost.")
        else:
            insights.append("BFS found a cheaper path (rare case, depends on graph).")

        # Efficiency comparison
        if node_diff > 0:
            insights.append(f"A* explored {node_diff} fewer nodes due to heuristic guidance.")
        elif node_diff == 0:
            insights.append("Both algorithms explored the same number of nodes.")
        else:
            insights.append("A* explored more nodes in this case (possible with weak heuristic).")

        return insights