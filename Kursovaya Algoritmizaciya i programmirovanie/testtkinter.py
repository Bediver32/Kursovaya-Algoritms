import tkinter as tk
from tkinter import ttk
from tkcalendar import Calendar

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        
        self.title("Календарь")
        self.geometry("300x150")
        
        # Поле ввода для даты
        self.entry = ttk.Entry(self)
        self.entry.pack(pady=20)
        
        # Кнопка для открытия календаря
        open_calendar_button = ttk.Button(self, text="Открыть календарь", command=self.open_calendar)
        open_calendar_button.pack()
    
    def open_calendar(self):
        # Открываем новое окно с календарем
        calendar_window = tk.Toplevel(self)
        calendar_window.title("Выберите дату")
        
        # Создаем календарь
        cal = Calendar(calendar_window, selectmode="day")
        cal.pack(padx=10, pady=10)
        
        # Добавляем кнопку подтверждения выбора даты
        confirm_button = ttk.Button(calendar_window, text="Выбрать", command=lambda: self.confirm_date(cal.get_date()))
        confirm_button.pack(pady=10)
    
    def confirm_date(self, date):
        # Заполняем поле ввода выбранной датой
        self.entry.delete(0, tk.END)
        self.entry.insert(0, date)
        
        # Закрываем окно календаря
        top = self.winfo_children()[0]
        if top.winfo_class() == 'Toplevel':
            top.destroy()

if __name__ == "__main__":
    app = App()
    app.mainloop()