import tkinter as tk

root = tk.Tk()

tk.Button(text="ALL IS WELL").pack(side=tk.TOP, expand=tk.YES, fill=tk.BOTH)
tk.Button(text="BACK TO BASICS").pack(side=tk.TOP, expand=tk.YES, fill=tk.BOTH)
tk.Button(text="LEFT").pack(side=tk.LEFT, expand=tk.YES, fill=tk.BOTH, anchor=tk.NW)
tk.Button(text="CENTER").pack(side=tk.LEFT, expand=tk.YES, fill=tk.BOTH, anchor=tk.CENTER)
tk.Button(text="RIGHT").pack(side=tk.RIGHT, expand=tk.YES, fill=tk.BOTH, anchor=tk.NE)

root.mainloop()