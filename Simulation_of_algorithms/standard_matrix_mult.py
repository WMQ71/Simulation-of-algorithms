import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import numpy as np

def run_code():
    """Return the algorithm code as text for the Code tab"""
    code = """def matrix_multiply(A, B):
    n, m = len(A), len(B[0])
    p = len(B)
    C = [[0]*m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            for k in range(p):
                C[i][j] += A[i][k] * B[k][j]
    return C

# Example run
A = [[1,2,3],[4,5,6]]
B = [[7,8],[9,10],[11,12]]
print(matrix_multiply(A,B))
# Output: [[58,64],[139,154]]
"""
    return code

def visualize(parent_frame):
    """Interactive Standard Matrix Multiplication visualization"""
    for widget in parent_frame.winfo_children():
        widget.destroy()

    # Example matrices
    A = np.array([[1,2,3],[4,5,6]])
    B = np.array([[7,8],[9,10],[11,12]])
    n, m = A.shape[0], B.shape[1]
    p = A.shape[1]
    C = np.zeros((n,m), dtype=int)

    steps = []

    def record_step(i,j,k=None,done=False):
        steps.append({
            "A": A.copy(),
            "B": B.copy(),
            "C": C.copy(),
            "i": i, "j": j, "k": k,
            "done": done
        })

    # Perform multiplication with recording
    for i in range(n):
        for j in range(m):
            for k in range(p):
                C[i][j] += A[i][k]*B[k][j]
                record_step(i,j,k)
            record_step(i,j,done=True)

    # Create figure
    fig, axes = plt.subplots(1,3, figsize=(9,3))
    canvas = FigureCanvasTkAgg(fig, master=parent_frame)
    canvas.get_tk_widget().pack(fill="both", expand=True)

    # Control panel
    control_frame = ttk.Frame(parent_frame)
    control_frame.pack(fill="x", pady=5)

    ttk.Label(control_frame, text="Speed (sec):").pack(side="left", padx=5)
    speed_var = tk.DoubleVar(value=0.8)
    speed_scale = ttk.Scale(control_frame, from_=0.2, to=2.0,
                            orient="horizontal", variable=speed_var)
    speed_scale.pack(side="left", fill="x", expand=True, padx=5)

    replay_btn = ttk.Button(control_frame, text="Replay")
    replay_btn.pack(side="right", padx=5)

    current_step = {"i":0}

    def draw_matrix(ax, M, highlight=None, color="skyblue", title=""):
        ax.clear()
        rows, cols = M.shape
        ax.set_xticks(range(cols))
        ax.set_yticks(range(rows))
        ax.set_xticklabels([])
        ax.set_yticklabels([])
        ax.set_title(title)
        for i in range(rows):
            for j in range(cols):
                rect_color = color
                if highlight and (i,j) in highlight:
                    rect_color = "orange" if title!="C" else "green"
                ax.add_patch(plt.Rectangle((j,i),1,1,fill=True,color=rect_color,ec="black"))
                ax.text(j+0.5,i+0.5,str(M[i,j]),ha="center",va="center",color="black")
        ax.set_xlim(0,cols)
        ax.set_ylim(0,rows)
        ax.invert_yaxis()

    def draw_step():
        snap = steps[current_step["i"]]
        i,j,k,done = snap["i"],snap["j"],snap["k"],snap["done"]

        # Highlights
        highlightA = [(i,k)] if k is not None else []
        highlightB = [(k,j)] if k is not None else []
        highlightC = [(i,j)] if done or k is not None else []

        draw_matrix(axes[0], snap["A"], highlight=highlightA, title="Matrix A")
        draw_matrix(axes[1], snap["B"], highlight=highlightB, title="Matrix B")
        draw_matrix(axes[2], snap["C"], highlight=highlightC, title="Matrix C")

        fig.suptitle(f"Step {current_step['i']+1}/{len(steps)}", fontsize=12)
        canvas.draw()

        current_step["i"] += 1
        if current_step["i"] < len(steps):
            delay = int(speed_var.get()*1000)
            parent_frame.after(delay, draw_step)

    def replay():
        current_step["i"]=0
        draw_step()

    replay_btn.config(command=replay)

    draw_step()

def report():
    return (
"       ضرب المصفوفات القياسي (Matrix Multiplication)\n"

"ما هي: ضرب مصفوفتين لإنتاج مصفوفة جديدة حيث كل عنصر هو مجموع حاصل ضرب عناصر الصف والعمود.\n"

"عمله: معالجة البيانات في الصور، الرسومات، أو الحسابات العلمية.\n"

"التعقيد الزمني: O(m × n × p) للمصفوفات بأبعاد m×n و n×p.\n"

"التعقيد المكاني: O(m × p) للمصفوفة الناتجة.\n"

    )
