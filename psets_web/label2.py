import tkinter as tk

root = tk.Tk()
root.resizable(False, False)

greeting = tk.Label(root, text="Hello, World!", fg="white", bg="black")
goodbye = tk.Label(root, text="Goodbye, World!")

def on_click_1():
    greeting.config(text="Hello!", fg="black", bg="white")

def on_click_2():
    goodbye.config(text="Goodbye!", fg="black", bg="white")

button1 = tk.Button(root, text="Say Hello", command=on_click_1)
button2 = tk.Button(root, text="Say Goodbye", command=on_click_2)

greeting.grid(column=0, row=0, sticky="nsew")
button1.grid(column=1, row=0, sticky="ew")
goodbye.grid(column=0, row=1)
button2.grid(column=1, row=1)



root.mainloop()