import streamlit as st
import pandas as pd
import time
from utils.graph import TrafficGraph
from utils.traffic import TrafficSimulator
from algorithms.bfs import BFS
from algorithms.astar import AStar
from utils.visualization import GraphVisualizer
from analysis.comparison import PerformanceComparison

# --- UI Configuration ---
st.set_page_config(
    page_title="Smart Traffic Navigation System",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern look
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    h1 {
        color: #2c3e50;
        text-align: center;
        margin-bottom: 30px;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #3498db;
        color: white;
    }
    .stTable {
        font-size: 1.6rem !important;
        width: 100% !important;
    }
    .stTable td {
        padding: 10px !important;
    }
    .stTable th {
        background-color: #3498db !important;
        color: white !important;
        padding: 10px !important;
        font-size: 1.4rem !important;
    }
</style>
""", unsafe_allow_html=True)

# --- State Management ---
if 'graph' not in st.session_state:
    st.session_state.graph = TrafficGraph()
if 'simulator' not in st.session_state:
    st.session_state.simulator = TrafficSimulator(st.session_state.graph)

# --- Sidebar Controls ---
st.sidebar.title("Simulation Controls")
st.sidebar.markdown("---")

# Traffic Parameters
st.sidebar.subheader("Traffic Conditions")
peak_hour = st.sidebar.checkbox("Peak Hour Mode (1.5x weight multiplier)", value=False)
congestion_level = st.sidebar.slider("Congestion Factor", 0.0, 1.0, 0.4)

if st.sidebar.button("Update Traffic Simulation"):
    st.session_state.simulator.update_traffic(is_peak_hour=peak_hour, congestion_level=congestion_level)
    st.sidebar.success("Traffic updated successfully!")

st.sidebar.markdown("---")

# Node Selection
st.sidebar.subheader("Route Selection")
all_nodes = st.session_state.graph.get_all_nodes()
source = st.sidebar.selectbox("Select Source Node", all_nodes, index=0)
destination = st.sidebar.selectbox("Select Destination Node", all_nodes, index=len(all_nodes)-1)

# --- Main Dashboard ---
st.title("AI-Based Smart Traffic Navigation System")
st.markdown("""
Compute optimal routes between locations using uninformed (**BFS**) and informed (**A***) search algorithms 
with real-time traffic simulation.
""")

col1, col2 = st.columns([1.2, 1])

with col1:
    st.subheader("City Traffic Graph Visualization")
    visualizer = GraphVisualizer(st.session_state.graph)
    
    # Run Algorithms
    bfs_solver = BFS(st.session_state.graph)
    astar_solver = AStar(st.session_state.graph)
    
    bfs_res = bfs_solver.search(source, destination)
    astar_res = astar_solver.search(source, destination)
    
    # Plot results
    plt_graph = visualizer.plot_graph(bfs_path=bfs_res["path"], astar_path=astar_res["path"], 
                                      title=f"Navigation: {source} → {destination}")
    st.pyplot(plt_graph)

with col2:
    st.subheader("Performance Analysis")
    
    # Summary Metrics for A* (Informed)
    st.markdown("**A* informed Search Metrics**")
    m1, m2 = st.columns(2)
    m1.metric("Path Cost", f"{astar_res['cost']:.1f}")
    m2.metric("Nodes Explored", len(astar_res['explored_nodes']))
    
    st.markdown("---")
    
    # Summary Metrics for BFS (Uninformed)
    st.markdown("**BFS uninformed Search Metrics**")
    m3, m4 = st.columns(2)
    m3.metric("Path Cost", f"{bfs_res['cost']:.1f}")
    m4.metric("Nodes Explored", len(bfs_res['explored_nodes']))
    
    st.markdown("---")
    
    # Comparison table
    st.subheader("Metric Comparison Table")
    comparison = PerformanceComparison(bfs_res, astar_res)
    df = comparison.generate_report()
    st.table(df)

# --- Detailed Insights ---
# st.markdown("---")
# st.subheader("System Insights")
# insights = comparison.get_insights()
# for insight in insights:
#     st.info(insight)

# --- Legend ---
# with st.expander("ℹLegend & Logic"):
#     st.markdown("""
#     - **Red Line**: BFS Path (shortest path by node count, ignoring traffic).
#     - **Green Dashed Line**: A* Path (most optimal path by cost, considering traffic).
#     - **Edge Labels**: Current cost (Distance + Traffic Delay + Congestion).
#     - **Heuristic**: $h(n)$ is pre-defined for nodes (estimated distance to goal).
#     - **Optimization**: A* uses $f(n) = g(n) + h(n)$ to minimize search space.
#     """)

# --- Real-Time Update Simulation (Optional Bonus) ---
if st.sidebar.toggle("Enable Live Traffic Updates (Dynamic Mode)"):
    # Clear the simulation log
    st.empty()
    time.sleep(1)
    st.rerun()
