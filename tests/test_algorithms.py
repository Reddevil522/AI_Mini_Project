import pytest
from utils.graph import TrafficGraph
from algorithms.bfs import BFS
from algorithms.astar import AStar

@pytest.fixture
def graph():
    g = TrafficGraph()
    g.reset_traffic()
    return g

def test_bfs_path(graph):
    # For A -> F, BFS should find the shortest path by node count (A->B->D->F or A->B->E->F or A->C->E->F)
    # BFS implementation (uninformed) usually takes the first valid path found
    # In our graph, A->B->D->F is 4 nodes, A->B->E->F is 4 nodes, A->C->E->F is 4 nodes.
    bfs = BFS(graph)
    result = bfs.search('A', 'F')
    assert result['path'][0] == 'A'
    assert result['path'][-1] == 'F'
    assert len(result['path']) > 0

def test_astar_path(graph):
    # A* should find the cheapest path.
    # Base costs:
    # A->B->D->F: 2+4+11 = 17
    # A->B->E->F: 2+10+2 = 14
    # A->C->E->F: 5+3+2 = 10
    # Expected: A->C->E->F
    astar = AStar(graph)
    result = astar.search('A', 'F')
    assert result['path'] == ['A', 'C', 'E', 'F']
    assert result['cost'] == 10

def test_astar_no_path(graph):
    # Testing a non-existent goal node
    astar = AStar(graph)
    result = astar.search('A', 'Z')
    assert result['path'] is None
    assert result['cost'] == float('inf')

def test_bfs_no_path(graph):
    bfs = BFS(graph)
    result = bfs.search('A', 'Z')
    assert result['path'] is None
