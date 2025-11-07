import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import networkx as nx
from collections import deque

def run_code():
    """Return the algorithm code as text for the Code tab"""
    code = """def dfs(graph, start):
    visited = set()
    stack = [start]
    order = []
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            order.append(node)
            for neigh in reversed(graph[node]):
                if neigh not in visited:
                    stack.append(neigh)
    return order

def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neigh in graph[node]:
            if neigh not in visited:
                visited.add(neigh)
                queue.append(neigh)
    return order

# Example run
graph = {
    'A':['B','C'],
    'B':['D','E'],
    'C':['F'],
    'D':[],
    'E':['F'],
    'F':[]
}
print(dfs(graph,'A'))  # ['A','C','F','B','E','D']
print(bfs(graph,'A'))  # ['A','B','C','D','E','F']
"""
    return code

def visualize(parent_frame):
    """Interactive Graph Traversal visualization (DFS & BFS)"""
    for widget in parent_frame.winfo_children():
        widget.destroy()

    # Example graph
    graph = {
        'A':['B','C'],
        'B':['D','E'],
        'C':['F'],
        'D':[],
        'E':['F'],
        'F':[]
    }

    # Build networkx graph
    G = nx.DiGraph()
    for node, neighs in graph.items():
        for n in neighs:
            G.add_edge(node,n)

    pos = nx.spring_layout(G, seed=42)

    # Steps storage
    steps = []

    def record_step(current, visited, title):
        steps.append((current, set(visited), title))

    def dfs_trace(start):
        visited = set()
        stack = [start]
        while stack:
            node = stack.pop()
            if node not in visited:
                visited.add(node)
                record_step(node, visited, f"DFS visiting {node}")
                for neigh in reversed(graph[node]):
                    if neigh not in visited:
                        stack.append(neigh)

    def bfs_trace(start):
        visited = set([start])
        queue = deque([start])
        while queue:
            node = queue.popleft()
            record_step(node, visited, f"BFS visiting {node}")
            for neigh in graph[node]:
                if neigh not in visited:
                    visited.add(neigh)
                    queue.append(neigh)

    # Default: DFS
    dfs_trace('A')

    # Create figure
    fig, ax = plt.subplots(figsize=(6,4))
    canvas = FigureCanvasTkAgg(fig, master=parent_frame)
    canvas.get_tk_widget().pack(fill="both", expand=True)

    # Control panel
    control_frame = ttk.Frame(parent_frame)
    control_frame.pack(fill="x", pady=5)

    ttk.Label(control_frame, text="Speed (sec):").pack(side="left", padx=5)
    speed_var = tk.DoubleVar(value=1.0)
    speed_scale = ttk.Scale(control_frame, from_=0.2, to=2.0,
                            orient="horizontal", variable=speed_var)
    speed_scale.pack(side="left", fill="x", expand=True, padx=5)

    algo_var = tk.StringVar(value="DFS")
    algo_menu = ttk.OptionMenu(control_frame, algo_var, "DFS", "DFS", "BFS")
    algo_menu.pack(side="left", padx=5)

    replay_btn = ttk.Button(control_frame, text="Replay")
    replay_btn.pack(side="right", padx=5)

    current_step = {"i":0}

    def draw_step():
        ax.clear()
        node, visited, title = steps[current_step["i"]]

        colors = []
        for n in G.nodes():
            if n == node:
                colors.append("orange")
            elif n in visited:
                colors.append("green")
            else:
                colors.append("skyblue")

        nx.draw(G, pos, with_labels=True, node_color=colors, ax=ax,
                node_size=800, font_weight="bold")

        ax.set_title(f"{title} (Step {current_step['i']+1}/{len(steps)})")
        canvas.draw()

        current_step["i"] += 1
        if current_step["i"] < len(steps):
            delay = int(speed_var.get()*1000)
            parent_frame.after(delay, draw_step)

    def replay():
        steps.clear()
        if algo_var.get()=="DFS":
            dfs_trace('A')
        else:
            bfs_trace('A')
        current_step["i"]=0
        draw_step()

    replay_btn.config(command=replay)

    draw_step()

def report():
    return (
"       اجتياز الرسوم البيانية (DFS / BFS)\n"

"ما هي: زيارة جميع العقد في الرسم البياني بطريقة منظمة (عمق أولاً أو عرض أولاً).\n"

"عمله: استكشاف أو البحث في الرسوم البيانية.\n"

"التعقيد الزمني: O(V + E) حيث V عدد العقد و E عدد الحواف.\n"

"التعقيد المكاني: O(V).\n"

    )
