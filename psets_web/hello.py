import tkinter as tk

root = tk.Tk()
root.title("Greetings to the World!")
label = tk.Label(root, text="Hello, World!")
label.grid(row=0, column=0)
root.mainloop()