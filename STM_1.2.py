# Simple_Task_Manager ver1.10 by VS
import tkinter as tk

# ---------------- The Functions -------------------------------------
def SetupW(win_name, ww, wh):
    root.title(win_name)
    window_width = ww
    window_height = wh
    root.geometry(f"{window_width}x{window_height}")

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    position_x = (screen_width - window_width) // 2
    position_y = (screen_height - window_height) // 2
    root.geometry(f"+{position_x}+{position_y}")

def add_task(event=None):  # Добавлен необязательный параметр event
    task = task_entry.get().strip()
    if task:
        todo_listBox.insert(tk.END, task)
        task_entry.delete(0, tk.END)

def delete_task(event=None):  # Добавлен необязательный параметр event
    # Удаление из активного списка (текущие или выполненные)
    active_widget = root.focus_get()
    if active_widget in [todo_listBox, done_listBox]:
        selected = active_widget.curselection()
        if selected:
            active_widget.delete(selected[0])

def move_task(event=None):  # Добавлен необязательный параметр event
    selected_t = todo_listBox.curselection()
    if selected_t:
        task_text = todo_listBox.get(selected_t)
        todo_listBox.delete(selected_t)
        done_listBox.insert(tk.END, task_text)
# --------------------------------------------------------------------

root = tk.Tk()
SetupW('Список дел    v 1.1', 500, 600)

# Обработка горячих клавиш (добавлено)
root.bind("<Return>", add_task)  # Enter в поле ввода
root.bind("<Delete>", delete_task)  # Del в любом списке

# Создаем рамку для области ввода задачи
input_frame = tk.LabelFrame(root, text=" Новая задача ", padx=10, pady=10, relief=tk.GROOVE, borderwidth=2)
input_frame.pack(padx=10, pady=5, fill=tk.X)

label1 = tk.Label(input_frame, text='Введите задачу:')
label1.pack(anchor="w")
task_entry = tk.Entry(input_frame, width=70, bg="LightYellow1")
task_entry.pack(fill=tk.X)
task_entry.focus_set()  # Автофокус на поле ввода (добавлено)

add_task_button = tk.Button(input_frame, text="Добавить задачу", command=add_task)
add_task_button.pack(pady=5)
# --------------------------------------------------------------------
# Создаем рамку для списка задач
tasks_frame = tk.LabelFrame(root, text=" Текущие задачи ", padx=10, pady=10, relief=tk.GROOVE, borderwidth=2)
tasks_frame.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

todo_listBox = tk.Listbox(tasks_frame, height=10, width=70, bg="pale goldenrod")
todo_listBox.pack(fill=tk.BOTH, expand=True)
todo_listBox.bind("<Double-Button-1>", move_task)  # Перенос двойным кликом

button_frame = tk.Frame(tasks_frame)
button_frame.pack(pady=5)

del_task_button = tk.Button(button_frame, text="Удалить задачу", width=21, command=delete_task)
del_task_button.pack(side=tk.LEFT, padx=10)

mark_done_button = tk.Button(button_frame, text="Перенести в выполненные", command=move_task)
mark_done_button.pack(side=tk.LEFT, padx=10)
# --------------------------------------------------------------------
# Создаем рамку для выполненных задач
done_frame = tk.LabelFrame(root, text=" Выполненные задачи ", padx=10, pady=10, relief=tk.GROOVE, borderwidth=2)
done_frame.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

done_listBox = tk.Listbox(done_frame, height=10, width=70, bg="green1")
done_listBox.pack(fill=tk.BOTH, expand=True)
done_listBox.bind("<Double-Button-1>", delete_task)  # Удаление двойным кликом
#------------------------------------------------------------------------
root.mainloop()