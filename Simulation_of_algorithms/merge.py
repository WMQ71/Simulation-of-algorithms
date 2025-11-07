import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

def run_code():
    code = """def merge_sort(arr, l, r):
    if l >= r:
        return
    m = (l + r) // 2
    merge_sort(arr, l, m)
    merge_sort(arr, m+1, r)
    merge(arr, l, m, r)

def merge(arr, l, m, r):
    L = arr[l:m+1]
    R = arr[m+1:r+1]
    i = j = 0
    k = l
    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1
    while i < len(L):
        arr[k] = L[i]
        i += 1
        k += 1
    while j < len(R):
        arr[k] = R[j]
        j += 1
        k += 1

arr = [38, 27, 43, 10, 82, 5]
merge_sort(arr, 0, len(arr)-1)
print(arr)  # [5, 10, 27, 38, 43, 82]
"""
    return code

def visualize(parent_frame):
    """Merge Sort visualization with immediate swaps and green for sorted values"""
    for widget in parent_frame.winfo_children():
        widget.destroy()

    initial_arr = [38, 27, 43, 10, 82, 5]
    arr = initial_arr[:]
    steps = []

    def record_step(title, sorted_indices=None):
        steps.append({
            "array": list(arr),
            "sorted": list(sorted_indices) if sorted_indices else [],
            "title": title
        })

    def merge(a, l, m, r):
        L = a[l:m+1]
        R = a[m+1:r+1]
        i = j = 0
        k = l
        while i < len(L) and j < len(R):
            if L[i] <= R[j]:
                a[k] = L[i]
                record_step(f"Placed {L[i]} at index {k}", [k])
                i += 1
            else:
                a[k] = R[j]
                record_step(f"Placed {R[j]} at index {k}", [k])
                j += 1
            k += 1
        while i < len(L):
            a[k] = L[i]
            record_step(f"Placed {L[i]} at index {k}", [k])
            i += 1
            k += 1
        while j < len(R):
            a[k] = R[j]
            record_step(f"Placed {R[j]} at index {k}", [k])
            j += 1
            k += 1
        # بعد دمج هذا الجزء نعتبره مرتب
        record_step(f"Segment [{l}:{r}] merged", list(range(l, r+1)))

    def merge_sort_visual(a, l, r):
        if l >= r:
            return
        m = (l + r) // 2
        merge_sort_visual(a, l, m)
        merge_sort_visual(a, m+1, r)
        merge(a, l, m, r)

    record_step("Original Array", [])
    merge_sort_visual(arr, 0, len(arr)-1)
    record_step("Final Sorted Array", list(range(len(arr))))

    # Create figure
    fig, ax = plt.subplots(figsize=(7, 4))
    canvas = FigureCanvasTkAgg(fig, master=parent_frame)
    canvas.get_tk_widget().pack(fill="both", expand=True)

    # Control panel
    control_frame = ttk.Frame(parent_frame)
    control_frame.pack(fill="x", pady=5)

    ttk.Label(control_frame, text="Speed (sec):").pack(side="left", padx=5)
    speed_var = tk.DoubleVar(value=0.5)
    speed_scale = ttk.Scale(control_frame, from_=0.1, to=2.0, orient="horizontal",
                            variable=speed_var)
    speed_scale.pack(side="left", fill="x", expand=True, padx=5)

    replay_btn = ttk.Button(control_frame, text="Replay")
    replay_btn.pack(side="right", padx=5)

    current_step = {"i": 0}

    def draw_step():
        ax.clear()
        snap = steps[current_step["i"]]
        array = snap["array"]
        sorted_idx = snap["sorted"]
        title = snap["title"]

        colors = ["skyblue"] * len(array)
        for idx in sorted_idx:
            if 0 <= idx < len(array):
                colors[idx] = "green"

        ax.bar(range(len(array)), array, color=colors)

        # Show values under bars
        for idx, val in enumerate(array):
            ax.text(idx, -2, str(val), ha='center', va='top', fontsize=9, color="black")

        ax.set_title(f"{title} (Step {current_step['i']+1}/{len(steps)})")
        ax.set_ylim(-5, max(initial_arr) + 10)
        canvas.draw()

        current_step["i"] += 1
        if current_step["i"] < len(steps):
            delay = int(speed_var.get() * 1000)
            parent_frame.after(delay, draw_step)

    def replay():
        current_step["i"] = 0
        draw_step()

    replay_btn.config(command=replay)

    draw_step()

def report():
    return (
        "دمج الترتيب (Merge Sort)\n"

"ما هي: خوارزمية فرق تسد تقسم المصفوفة إلى نصفين، ترتب كل نصف، ثم تدمج النصفين.\n"

"عمله: ترتيب العناصر بكفاءة عالية مع الحفاظ على الاستقرار.\n"

"التعقيد الزمني: O(n log n) في جميع الحالات.\n"

"التعقيد المكاني: O(n).\n"

    )
