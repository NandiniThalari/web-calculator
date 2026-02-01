import tkinter as tk

def click(key):
    if key == "=":
        try:
            entry_var.set(str(eval(entry_var.get())))
        except:
            entry_var.set("Error")
    elif key == "C":
        entry_var.set("")
    else:
        entry_var.set(entry_var.get() + key)

root = tk.Tk()
root.title("Simple Calculator")

entry_var = tk.StringVar()
entry = tk.Entry(root, textvariable=entry_var, font=("Arial", 20), justify='right')
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

buttons = [
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    '0','C','=','+'
]

row = 1
col = 0
for b in buttons:
    tk.Button(root, text=b, width=5, height=2, font=("Arial", 18),
              command=lambda x=b: click(x)).grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col > 3:
        col = 0
        row += 1

root.mainloop() 