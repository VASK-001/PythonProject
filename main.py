import tkinter as tk

def sayhello():
    thename = entry.get()
    label1.config(text = f'Приветствую Вас, {thename} !!')
    button.pack_forget()
    entry.pack_forget()
    
# создаём окно и называем его
root = tk.Tk()
root.title('Наше Вам с кисточкой!')

# создаём надпись и поле ввода
label1 = tk.Label(root, text = ' Введите Ваше имя: ')
label1.pack()

entry = tk.Entry(root)
entry.pack()

button = tk.Button(root, text='Потом нажмите', command=sayhello)
button.pack()

root.mainloop()

