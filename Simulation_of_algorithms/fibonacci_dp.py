import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

def run_code():
    """Return the algorithm code as text for the Code tab"""
    code = """def fibonacci_dp(n):
    # Dynamic Programming approach
    if n <= 1:
        return n
    dp = [0]*(n+1)
    dp[0], dp[1] = 0, 1
    for i in range(2, n+1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]

# Example run
print(fibonacci_dp(10))  # Output: 55
"""
    return code

def visualize(parent_frame):
    """Interactive Fibonacci DP visualization with labels, speed control, and replay"""
    for widget in parent_frame.winfo_children():
        widget.destroy()

    n = 10  # عدد الحدود المراد حسابها
    dp = [0]*(n+1)
    dp[0], dp[1] = 0, 1

    steps = []

    def record_step(current_idx, title):
        steps.append((list(dp), current_idx, title))

    record_step(0, "Initialize dp[0]=0")
    record_step(1, "Initialize dp[1]=1")

    for i in range(2, n+1):
        dp[i] = dp[i-1] + dp[i-2]
        record_step(i, f"dp[{i}] = dp[{i-1}] + dp[{i-2}] = {dp[i]}")

    # Create figure
    fig, ax = plt.subplots(figsize=(9, 4))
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
        array, current_idx, title = steps[current_step["i"]]

        colors = ["skyblue"] * len(array)
        for idx in range(current_idx):
            colors[idx] = "green"
        colors[current_idx] = "orange"

        ax.bar(range(len(array)), array, color=colors)

        # Show values under bars
        for idx, val in enumerate(array):
            ax.text(idx, -2, str(val), ha='center', va='top', fontsize=9, color="black")

        ax.set_title(f"{title} (Step {current_step['i']+1}/{len(steps)})")
        ax.set_ylim(-5, max(array)+10 if max(array)>0 else 5)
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
"        فيبوناتشي بالبرمجة الديناميكية (Fibonacci DP)\n"

"ما هي: حساب عناصر متسلسلة فيبوناتشي باستخدام تخزين القيم السابقة لتجنب التكرار.\n"

"عمله: إيجاد القيمة n من متسلسلة فيبوناتشي بسرعة وكفاءة.\n"

"التعقيد الزمني: O(n).\n"

"التعقيد المكاني: O(1) مع التحسين.\n"

    )
