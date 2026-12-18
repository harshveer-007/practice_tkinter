import tkinter as tk

root = tk.Tk()
root.geometry("100x100")
label = tk.Label(root, text="Hello, World!")
label.grid(column=0, row=0)

root.mainloop()