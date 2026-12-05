# This is challenge program I gave myself to learn how to use tkinter. 
# The program would display 9 buttons whose values range from 1 to 9 and if you click on them the number will be displayed on
# the screen. Implemted once the button would display 1 on screen but would not display it again. The button can only be used 
# once. 


import tkinter as tk

root = tk.Tk()

def on_click(label, button): # would display 1 once button is clicked only once.
    def callback():
        label["text"] = button["text"]
    button["command"] = callback

button_1 = tk.Button(root, text="1") # The button widget 
button_1.grid(row=1, column=1, sticky="nsew")

value_var = tk.StringVar() # The label widget being used as display panel
value_label = tk.Label(root)
value_label.grid(row=0, column=1, sticky="nsew")
on_click(value_label, button_1)

root.mainloop()


# next goal: clicking button would display multiple 1s on the screen and adding a button to delete them. 
