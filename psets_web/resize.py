import tkinter as tk

root = tk.Tk()
root.resizable(False, False)
label = tk.Label(root, text="Hello, World!")
label.grid(column=0, row=0)
root.mainloop()