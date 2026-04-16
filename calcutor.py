import tkinter as tk
from tkinter import messagebox
class CalculatorApp:
    
    def __init__(self, root):
        self.root = root
        self.root.title("kalkulator dasar")
        
#variabel untuk imput dan output 
        self.input_text = tk.StringVar()
        self.output_text = tk.StringVar()
    
#frame untuk input dan output
        self.entry = tk.Entry(root, textvariable=self.input_text, font=('Arial', 20), justify='right')
        self.entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        self.result_entry = tk.Entry(root, textvariable=self.output_text, font=('Arial', 20), justify='right', state='readonly')
        self.result_entry.grid(row=1, column=0, columnspan=4, padx=10, pady=10, ipadx=10, ipady=10)
#frame untuk tombol
        buttons = [
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2),
            ('/', 2, 3),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2),
            ('*', 3, 3),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2),
            ('-', 4, 3),
            ('0', 5, 0), ('.', 5, 1), ('=', 5, 2),
            ('+', 5, 3),
            ('C', 6, 0)
        ]
        
        for (text, row, col) in buttons:
            button = tk.Button(root, text=text, font=('arial', 18), command=lambda t=text: self.on_click(t))
            button.grid(row=row, column=col, padx=5, pady=5, ipadx=10, ipady=10)
            
    def on_click(self, char):
        if char == 'C':
            self.input_text.set("")
            self.output_text.set("")
        elif char == '=':
            try:
                result = eval(self.input_text.get())
                self.output_text.set(str(result))
            except:
                self.output_text.set("Error")
        else:
            current = self.input_text.get()
            self.input_text.set(current + char)
                
if __name__ == "__main__":
    root = tk.Tk()
    kalkulator = CalculatorApp(root)
    root.mainloop()