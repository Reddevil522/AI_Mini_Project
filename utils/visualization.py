import networkx as nx
import matplotlib.pyplot as plt

class GraphVisualizer:
    """
    Visualization module to render the traffic graph and highlighted paths.
    """
    def __init__(self, graph):
        self.graph = graph

    def plot_graph(self, bfs_path=None, astar_path=None, title="Traffic Navigation Graph"):
        """
        Plots the graph using matplotlib and networkx.
        BFS Path -> Red
        A* Path -> Green
        Explored nodes -> Yellow (if we want to show them)
        """
        G = nx.DiGraph()
        
        # Add edges from the graph
        for u, v, cost in self.graph.get_all_edges():
            G.add_edge(u, v, weight=cost)
            
        # Layout for the nodes
        # We'll use a circular or spring layout for better spacing
        pos = nx.spring_layout(G, seed=42)
        
        plt.figure(figsize=(10, 6))
        
        # Draw all nodes
        nx.draw_networkx_nodes(G, pos, node_size=1000, node_color='lightblue', edgecolors='black')
        nx.draw_networkx_labels(G, pos, font_size=12, font_family='sans-serif', font_weight='bold')
        
        # Draw all edges (default gray)
        nx.draw_networkx_edges(G, pos, edgelist=G.edges(), edge_color='gray', width=1, arrows=True, arrowsize=20)
        
        # Edge labels showing current costs
        edge_labels = {(u, v): f"{d['weight']:.1f}" for u, v, d in G.edges(data=True)}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=10)
        
        # Highlight BFS path if provided (Red)
        if bfs_path:
            bfs_edges = [(bfs_path[i], bfs_path[i+1]) for i in range(len(bfs_path) - 1)]
            nx.draw_networkx_edges(G, pos, edgelist=bfs_edges, edge_color='red', width=3, label="BFS Path")
            
        # Highlight A* path if provided (Green)
        if astar_path:
            astar_edges = [(astar_path[i], astar_path[i+1]) for i in range(len(astar_path) - 1)]
            nx.draw_networkx_edges(G, pos, edgelist=astar_edges, edge_color='green', width=3, label="A* Path", style='dashed')
            
        plt.title(title, fontsize=15)
        plt.legend(scatterpoints=1)
        plt.axis('off')
        
        return plt
