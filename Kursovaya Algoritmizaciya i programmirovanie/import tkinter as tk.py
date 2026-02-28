import tkinter as tk
from tkinter import ttk
from tkcalendar import Calendar

def b1():
    global e5_label, W_1
    W_1 = tk.Toplevel()
    W_1.config(width=340, height=710, bg='')
    W_1.title('Регистрация')

    # Метки и поля ввода
    e1 = tk.Entry(W_1, bg='lightgrey', justify='left', borderwidth=0, width=32, font=('Arial', 13))
    e1.place(anchor=tk.NW, x=23, y=156)
    e2 = tk.Entry(W_1, bg='lightgrey', justify='left', borderwidth=0, width=32, font=('Arial', 13))
    e2.place(anchor=tk.NW, x=23, y=212)
    e3 = tk.Entry(W_1, bg='lightgrey', justify='left', borderwidth=0, width=32, font=('Arial', 13))
    e3.place(anchor=tk.NW, x=23, y=269)
    e4 = tk.Entry(W_1, bg='lightgrey', justify='left', borderwidth=0, width=32, font=('Arial', 13))
    e4.place(anchor=tk.NW, x=23, y=325)

    # Метка для отображения даты
    e5_label = tk.Label(W_1, bg='lightgrey', justify='left', borderwidth=0, width=32, font=('Arial', 13))
    e5_label.place(anchor=tk.NW, x=23, y=382)

    # Кнопка для вызова календаря
    b6b1 = tk.Button(W_1, text="Открыть календарь", command=show_calendar)
    b6b1.place(x=280, y=432, width=80, height=25)

    e7 = tk.Entry(W_1, bg='lightgrey', justify='left', borderwidth=0, width=32, font=('Arial', 13))
    e7.place(anchor=tk.NW, x=23, y=495)
    e8 = tk.Entry(W_1, bg='lightgrey', justify='left', borderwidth=0, width=32, font=('Arial', 13))
    e8.place(anchor=tk.NW, x=23, y=551)

    B1b2 = tk.Button(W_1, text='Зарегистрироваться', borderwidth=0, bg='green', fg='white',
                     font=('Arial', 13, 'bold'), activebackground='blue', command=W_1.destroy)
    B1b2.place(x=19, y=603, width=300, height=40)
    B1b2.bind('<Enter>', lambda event: B1b2.config(bg='yellow'))
    B1b2.bind('<Leave>', lambda event: B1b2.config(bg='green'))

    W_1.resizable(False, False)
    W_1.grab_set()
    W_1.mainloop()

# Функция для показа календаря
def show_calendar():
    calendar_window = tk.Toplevel(W_1)
    calendar_window.title("Выберите дату")

    # Создаем календарь
    cal = Calendar(calendar_window, selectmode="day")
    cal.pack(padx=10, pady=10)

    # Добавляем кнопку подтверждения выбора даты
    confirm_button = ttk.Button(calendar_window, text="Выбрать", command=lambda: confirm_date(cal.get_date(), e5_label))
    confirm_button.pack(pady=10)

# Функция для обновления метки с датой
def confirm_date(date, label_widget):
    # Заполняем метку выбранной датой
    label_widget.config(text=date)

    # Закрываем окно календаря
    top = W_1.winfo_children()[0]
    if top.winfo_class() == 'Toplevel':
        top.destroy()

# Запуск основной функции
b1()