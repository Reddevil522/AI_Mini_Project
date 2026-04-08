# 🚦 Smart Traffic Navigation System (BFS & A*)

An AI-powered traffic navigation dashboard that finds optimal routes using informed (A*) and uninformed (BFS) search algorithms.

## ✨ Features
- **Real-Time Traffic Simulation**: Model peak hours and congestion with dynamic weight updates.
- **Dual Algorithms**: Compare Breadth-First Search (BFS) and A* (A-Star) with heuristic guidance.
- **Interactive Dashboard**: Modern GUI built with Streamlit for visualization and simulation control.
- **Comparative Analysis**: Live metrics on path cost, nodes explored, and execution time.
- **Modular Design**: Clean, production-ready project architecture.

## 🏗️ Project Structure
- `main.py`: Streamlit entry point.
- `algorithms/`: contains BFS and A* search logic.
- `utils/`: contains graph, traffic, and visualization utilities.
- `analysis/`: contains performance comparison tools.
- `tests/`: contains unit tests for algorithms.

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- [Optional] Virtual environment

### Installation
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   streamlit run main.py
   ```

### Running Tests
To verify logic correctness, run:
```bash
pytest tests/test_algorithms.py
```

## 📊 Evaluation Logic
- **BFS**: Finds the shortest path based on the number of hops (ignoring traffic).
- **A***: Guarantees the most cost-efficient path by utilizing $f(n) = g(n) + h(n)$.

## 🛠️ Built With
- **NetworkX**: Graph modeling.
- **Matplotlib**: Static visualization.
- **Streamlit**: Dashboard and UI.
- **Pandas**: Performance reporting.
