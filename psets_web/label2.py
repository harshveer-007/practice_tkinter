import tkinter as tk

root = tk.Tk()
root.resizable(False, False)

greeting = tk.Label(root, text="Hello, World!", fg="white", bg="black")
goodbye = tk.Label(root, text="Goodbye, World!")

button1 = tk.Button(root, text="Say Hello")
button2 = tk.Button(root, text="Say Goodbye")

greeting.grid(column=0, row=0, sticky="nsew")
button1.grid(column=1, row=0, sticky="ew")
goodbye.grid(column=0, row=1)
button2.grid(column=1, row=1)



root.mainloop()