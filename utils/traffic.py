import random

class TrafficSimulator:
    """
    Simulation engine to generate dynamic traffic delays based on:
    - Random variance.
    - Peak hour multiplier.
    - Congestion factors.
    """
    def __init__(self, graph):
        self.graph = graph
        self.peak_hour_multiplier = 1.5
        self.congestion_factor = 0.2
        self.random_delays = {}
        self.is_peak_hour = False

    def update_traffic(self, is_peak_hour=False, congestion_level=0.5):
        """
        Updates the graph's edge costs based on current simulation parameters.
        
        Weight formula: 
        total_cost = base_distance + traffic_delay + (congestion_factor * congestion_level * base_distance)
        """
        self.is_peak_hour = is_peak_hour
        
        for u, neighbors in self.graph.base_graph.items():
            for v, base_dist in neighbors:
                # Random traffic delay: 0 to 5% of base distance + extra random value (0-3)
                traffic_delay = (random.random() * 0.05 * base_dist) + (random.random() * 3)
                
                # Apply peak hour multiplier to the traffic delay part
                if is_peak_hour:
                    traffic_delay *= self.peak_hour_multiplier
                
                # Add congestion factor to the total cost
                congestion_delay = (self.congestion_factor * congestion_level * base_dist)
                
                new_cost = base_dist + traffic_delay + congestion_delay
                self.graph.update_edge_cost(u, v, round(new_cost, 2))
                self.random_delays[(u, v)] = round(traffic_delay + congestion_delay, 2)

    def get_traffic_delay(self, u, v):
        """Returns the specific delay for a given edge."""
        return self.random_delays.get((u, v), 0)
