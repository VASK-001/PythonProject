# Simple_Task_Manager ver1.3.1 by VASK-001
# добавлена запись списков дел в файл my_tasks.txt и загрузка из него при старте
import tkinter as tk
from datetime import datetime
import os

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


def add_task(event=None):
    task = task_entry.get().strip()
    if task:
        todo_listBox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
        save_tasks()  # Автосохранение при добавлении


def delete_task(event=None):
    active_widget = root.focus_get()
    if active_widget in [todo_listBox, done_listBox]:
        selected = active_widget.curselection()
        if selected:
            active_widget.delete(selected[0])
            save_tasks()  # Автосохранение при удалении


def move_task(event=None):
    selected_t = todo_listBox.curselection()
    if selected_t:
        task_text = todo_listBox.get(selected_t)
        todo_listBox.delete(selected_t)
        done_listBox.insert(tk.END, task_text)
        save_tasks()  # Автосохранение при переносе


def save_tasks():
    with open("my_tasks.txt", "w", encoding="utf-8") as f:
        f.write(f"=============={datetime.now().strftime('%d-%m-%yy %H:%M:%S')}============\n")
        f.write("Список текущих дел:\n")
        f.write("\n".join(todo_listBox.get(0, tk.END)))
        f.write("\nСписок выполненных дел:\n")
        f.write("\n".join(done_listBox.get(0, tk.END)))


def load_tasks():
    if os.path.exists("my_tasks.txt"):
        with open("my_tasks.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
            current_section = None

            for line in lines:
                line = line.strip()
                if line.startswith("Список текущих дел:"):
                    current_section = "todo"
                elif line.startswith("Список выполненных дел:"):
                    current_section = "done"
                elif line and current_section == "todo" and not line.startswith("==="):
                    todo_listBox.insert(tk.END, line)
                elif line and current_section == "done" and not line.startswith("==="):
                    done_listBox.insert(tk.END, line)


def exit_program():
    save_tasks()

    # Базовый текст сообщения
    base_text = "Списки дел сохранены. До новых встреч !      "

    # Создаём метку с базовым текстом и начальным значением таймера
    exit_label = tk.Label(root, text=base_text + "7",
                          fg="green", font=("Arial", 12))
    exit_label.pack(pady=10)
    exit_button.pack_forget()  # Скрываем кнопку выхода

    # Функция обновления отсчёта
    def update_countdown(count):
        if count > 0:
            # Обновляем только цифру в конце строки
            exit_label.config(text=base_text + str(count))
            # Планируем следующее обновление через 1 секунду
            root.after(1000, update_countdown, count - 1)

    # Запускаем отсчёт
    update_countdown(7)

    # Закрытие программы через 7 секунд
    root.after(7000, lambda: [exit_label.pack_forget(), root.destroy()])
# --------------------------------------------------------------------

root = tk.Tk()
SetupW('Список дел    v 1.3.1', 500, 650)  # Увеличили высоту окна

# Обработка горячих клавиш
root.bind("<Return>", add_task)
root.bind("<Delete>", delete_task)

# Создаем рамку для области ввода задачи
input_frame = tk.LabelFrame(root, text=" Новая задача ", padx=10, pady=10, relief=tk.GROOVE, borderwidth=2)
input_frame.pack(padx=10, pady=5, fill=tk.X)

label1 = tk.Label(input_frame, text='Введите задачу:')
label1.pack(anchor="w")
task_entry = tk.Entry(input_frame, width=70, bg="LightYellow1")
task_entry.pack(fill=tk.X)
task_entry.focus_set()

add_task_button = tk.Button(input_frame, text="Добавить задачу", command=add_task)
add_task_button.pack(pady=5)
# --------------------------------------------------------------------
# Создаем рамку для списка задач
tasks_frame = tk.LabelFrame(root, text=" Текущие задачи ", padx=10, pady=10, relief=tk.GROOVE, borderwidth=2)
tasks_frame.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

todo_listBox = tk.Listbox(tasks_frame, height=10, width=70, bg="pale goldenrod")
todo_listBox.pack(fill=tk.BOTH, expand=True)
todo_listBox.bind("<Double-Button-1>", move_task)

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
done_listBox.bind("<Double-Button-1>", delete_task)

# Кнопка выхода (добавлено)
exit_button = tk.Button(root, text="Выйти", command=exit_program,
                       bg="orange", font=("Arial", 10))
exit_button.pack(pady=10)

# Загрузка задач при старте
load_tasks()

# Автосохранение при закрытии окна
root.protocol("WM_DELETE_WINDOW", lambda: [save_tasks(), root.destroy()])
#------------------------------------------------------------------------
root.mainloop()