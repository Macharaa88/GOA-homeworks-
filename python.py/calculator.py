import tkinter as tk

window = tk.Tk()
window.title("კალკულატორი")
window.geometry("400x450")
window.resizable(False, False)

entry = tk.Entry(window, font=("Arial", 24), justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=15, ipady=10, sticky="nsew")

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        clear()
        entry.insert(0, str(result))
    except:
        clear()
        entry.insert(0, "შეცდომა")

buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("C", 4, 0), ("0", 4, 1), ("=", 4, 2), ("+", 4, 3)
]

for text, row, col in buttons:
    if text == "C":
        command = clear
    elif text == "=":
        command = calculate
    else:
        command = lambda value=text: click(value)

    tk.Button(
        window,
        text=text,
        font=("Arial", 18),
        width=5,
        height=2,
        command=command
    ).grid(row=row, column=col, padx=3, pady=3)

window.mainloop()