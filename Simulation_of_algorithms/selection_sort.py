import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

def run_code():
    """Return the algorithm code as text for the Code tab"""
    code = """def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# Example run
arr = [64, 25, 12, 22, 11]
print(selection_sort(arr))  # Output: [11, 12, 22, 25, 64]
"""
    return code

def visualize(parent_frame):
    """Interactive Selection Sort visualization with labels, speed control, and replay"""
    for widget in parent_frame.winfo_children():
        widget.destroy()

    arr = [64, 25, 12, 22, 11]
    steps = []

    def record_step(array, highlight=None, min_idx=None, sorted_idx=None, title=""):
        steps.append((list(array), highlight, min_idx, sorted_idx, title))

    def selection_sort_visual(array):
        n = len(array)
        for i in range(n):
            min_idx = i
            record_step(array, highlight=[i], min_idx=min_idx, sorted_idx=list(range(i)), 
                        title=f"Start selecting index {i}")
            for j in range(i+1, n):
                record_step(array, highlight=[j], min_idx=min_idx, sorted_idx=list(range(i)), 
                            title=f"Comparing index {j} with min index {min_idx}")
                if array[j] < array[min_idx]:
                    min_idx = j
                    record_step(array, highlight=[j], min_idx=min_idx, sorted_idx=list(range(i)), 
                                title=f"New min found at index {j}")
            array[i], array[min_idx] = array[min_idx], array[i]
            record_step(array, highlight=[i, min_idx], sorted_idx=list(range(i+1)), 
                        title=f"Swapped index {i} with min index {min_idx}")

    record_step(arr, title="Original Array")
    selection_sort_visual(arr[:])
    record_step(sorted(arr), sorted_idx=list(range(len(arr))), title="Final Sorted Array")

    # Create figure
    fig, ax = plt.subplots(figsize=(7, 4))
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

    current_step = {"i": 0}

    def draw_step():
        ax.clear()
        array, highlight, min_idx, sorted_idx, title = steps[current_step["i"]]

        colors = ["skyblue"] * len(array)
        if highlight:
            for idx in highlight:
                colors[idx] = "orange"
        if min_idx is not None:
            colors[min_idx] = "red"
        if sorted_idx:
            for idx in sorted_idx:
                colors[idx] = "green"

        ax.bar(range(len(array)), array, color=colors)

        # Show values under bars
        for idx, val in enumerate(array):
            ax.text(idx, -2, str(val), ha='center', va='top', fontsize=9, color="black")

        ax.set_title(f"{title} (Step {current_step['i']+1}/{len(steps)})")
        ax.set_ylim(-5, max(array) + 10)
        canvas.draw()

        current_step["i"] += 1
        if current_step["i"] < len(steps):
            delay = int(speed_var.get()*1000)
            parent_frame.after(delay, draw_step)

    def replay():
        current_step["i"] = 0
        draw_step()

    replay_btn.config(command=replay)

    draw_step()

def report():
    return (
"         ترتيب الاختيار (Selection Sort)\n"

"ما هي: تقسيم المصفوفة إلى جزء مرتب وآخر غير مرتب، واختيار أصغر عنصر من الجزء غير المرتب ووضعه في الجزء المرتب.\n"

"عمله: ترتيب العناصر تصاعدياً.\n"

"التعقيد الزمني: O(n²) في جميع الحالات.\n"

"التعقيد المكاني: O(1).\n"


    )
