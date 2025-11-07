import tkinter as tk
from tkinter import ttk, scrolledtext

# استيراد الخوارزميات
import  graph
import standard_matrix_mult
import merge
import  linear_search
import  selection_sort
import  fibonacci_dp

algorithms = {
    "Graph Traversal": graph,
    "standard matrix multi": standard_matrix_mult,
    "Merge Sort": merge,
    "Linear Search": linear_search,
    "Selection Sort": selection_sort,
    "Fibonacci DP": fibonacci_dp
}

current_algo = None  # الخوارزمية المختارة

def select_algorithm(name):
    global current_algo
    current_algo = algorithms[name]
    # مسح المحتوى عند اختيار خوارزمية جديدة
    code_text.delete("1.0", tk.END)
    report_text.delete("1.0", tk.END)
    for widget in frame_canvas.winfo_children():
        widget.destroy()

def show_tab_content(event):
    """تحميل المحتوى المناسب عند تغيير التبويب"""
    if not current_algo:
        return
    tab = notebook.tab(notebook.select(), "text")
    if tab == "الكود":
        code_text.delete("1.0", tk.END)
        code_text.insert(tk.END, current_algo.run_code())
    elif tab == "المحاكاة":
        for widget in frame_canvas.winfo_children():
            widget.destroy()
        current_algo.visualize(frame_canvas)
    elif tab == "التقرير":
        report_text.delete("1.0", tk.END)
        report_text.insert(tk.END, current_algo.report())

# نافذة رئيسية
root = tk.Tk()
root.title("برنامج تعليمي للخوارزميات")

main_frame = ttk.Frame(root)
main_frame.pack(fill="both", expand=True)

# قائمة الخوارزميات (يسار)
frame_left = ttk.Frame(main_frame, width=200)
frame_left.pack(side="left", fill="y")

label = ttk.Label(frame_left, text="الخوارزميات", font=("Arial", 12, "bold"))
label.pack(pady=10)

for name in algorithms.keys():
    btn = ttk.Button(frame_left, text=name, command=lambda n=name: select_algorithm(n))
    btn.pack(fill="x", padx=10, pady=5)

# التبويبات (يمين)
frame_right = ttk.Frame(main_frame)
frame_right.pack(side="right", fill="both", expand=True)

notebook = ttk.Notebook(frame_right)
notebook.pack(fill="both", expand=True)

# تبويب الكود
frame_code = ttk.Frame(notebook)
notebook.add(frame_code, text="الكود")

code_text = scrolledtext.ScrolledText(frame_code, wrap="word", font=("Consolas", 11))
code_text.pack(fill="both", expand=True)

# تبويب المحاكاة
frame_visual = ttk.Frame(notebook)
notebook.add(frame_visual, text="المحاكاة")

frame_canvas = ttk.Frame(frame_visual)
frame_canvas.pack(fill="both", expand=True)

# تبويب التقرير
frame_report = ttk.Frame(notebook)
notebook.add(frame_report, text="التقرير")

report_text = scrolledtext.ScrolledText(frame_report, wrap="word", font=("Arial", 11))
report_text.pack(fill="both", expand=True)

# ربط حدث تغيير التبويب
notebook.bind("<<NotebookTabChanged>>", show_tab_content)

root.mainloop()
