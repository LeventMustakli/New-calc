import tkinter as tk
from calculator_logic import calculate
window = tk.Tk()
window.title("Калкулатор")
window.geometry("400x500")  
window.minsize(300, 400)

display_var = tk.StringVar()
display = tk.Entry(window, textvariable=display_var, font=("Arial", 24), bd=5, justify="right")
display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)

button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

for i, row in enumerate(button_values, 1): 
    for j, val in enumerate(row):
        tk.Button(window, text=val, font=("Arial", 18),
                  command=lambda v=val: calculate(v, display_var.set)
                 ).grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
total_rows = len(button_values) + 1  
total_cols = 4

for i in range(total_rows):
    window.rowconfigure(i, weight=1)

for j in range(total_cols):
    window.columnconfigure(j, weight=1)

if __name__ == "__main__":
    window.mainloop()
