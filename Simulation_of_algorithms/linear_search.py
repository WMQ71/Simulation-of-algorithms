import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

def run_code():
    """Return the algorithm code as text for the Code tab"""
    code = """def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

# Example run
arr = [72, 23, 12, 65, 87, 52, 33, 46]
print(linear_search(arr, 52))  # Output: 5
print(linear_search(arr, 100)) # Output: -1
"""
    return code

def visualize(parent_frame):
    """Interactive Linear Search visualization with labels and replay"""
    # Clear previous widgets
    for widget in parent_frame.winfo_children():
        widget.destroy()

    arr = [72, 23, 12, 65, 87, 52, 33, 46]
    target = 52  # العنصر المراد البحث عنه

    # Create figure embedded in Tkinter
    fig, ax = plt.subplots(figsize=(7, 4))
    canvas = FigureCanvasTkAgg(fig, master=parent_frame)
    canvas.get_tk_widget().pack(fill="both", expand=True)

    # Control panel
    control_frame = ttk.Frame(parent_frame)
    control_frame.pack(fill="x", pady=5)

    ttk.Label(control_frame, text="Speed (sec):").pack(side="left", padx=5)
    speed_var = tk.DoubleVar(value=0.8)
    speed_scale = ttk.Scale(control_frame, from_=0.2, to=2.0, orient="horizontal",
                            variable=speed_var)
    speed_scale.pack(side="left", fill="x", expand=True, padx=5)

    replay_btn = ttk.Button(control_frame, text="Replay")
    replay_btn.pack(side="right", padx=5)

    # Steps storage
    steps = []

    def record_step(array, highlight=None, found_index=None, title=""):
        steps.append((list(array), highlight, found_index, title))

    # Linear Search with recording
    def linear_search_visual(array, target):
        for i in range(len(array)):
            if array[i] == target:
                record_step(array, highlight=[i], found_index=i,
                            title=f"Found target {target} at index {i}")
                return i
            else:
                record_step(array, highlight=[i], title=f"Checking index {i}")
        record_step(array, title=f"Target {target} not found")
        return -1

    # Prepare steps
    record_step(arr, title="Original Array")
    linear_search_visual(arr, target)

    current_step = {"i": 0}

    def draw_step():
        ax.clear()
        array, highlight, found_index, title = steps[current_step["i"]]
        colors = ["skyblue"] * len(array)
        if highlight:
            for idx in highlight:
                colors[idx] = "orange"
        if found_index is not None:
            colors[found_index] = "green"

        ax.bar(range(len(array)), array, color=colors)

        # Show values under bars
        for idx, val in enumerate(array):
            ax.text(idx, -2, str(val), ha='center', va='top', fontsize=9, color="black")

        ax.set_title(f"{title} (Step {current_step['i']+1}/{len(steps)})")
        ax.set_ylim(-5, max(arr) + 10)
        canvas.draw()

        current_step["i"] += 1
        if current_step["i"] < len(steps):
            delay = int(speed_var.get() * 1000)
            parent_frame.after(delay, draw_step)

    def replay():
        current_step["i"] = 0
        draw_step()

    replay_btn.config(command=replay)

    # Start animation
    draw_step()

def report():
    return (
      "   البحث الخطي (Linear Search)\n"

"ما هي: فحص كل عنصر في القائمة بالتسلسل حتى العثور على العنصر المطلوب.\n"

"عمله: البحث عن عنصر محدد في قائمة غير مرتبة.\n"

"التعقيد الزمني: أفضل حالة O(1)، أسوأ حالة O(n)، متوسط O(n).\n"

"التعقيد المكاني: O(1).\n"

    )
