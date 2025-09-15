import tkinter as tk
from tkinter import messagebox
import math


class ScientificCalculatorApp:
    def __init__(self, master):
        self.master = master
        master.title("Red & Black Scientific Calculator")
        master.geometry("460x640")  # Bigger window for extra functions
        master.resizable(False, False)
        master.configure(bg="#000000")  # Pure black background

        self.expression = ""
        self.input_text = tk.StringVar()
        self.angle_mode = "RAD"  # Default mode: radians

        # --- Display Entry Field ---
        self.input_field = tk.Entry(master, textvariable=self.input_text,
                                    font=('Consolas', 28, 'bold'),
                                    bg="#111111", fg="#FF3333",
                                    bd=0, insertwidth=2, width=20,
                                    borderwidth=0, justify='right',
                                    highlightbackground="#FF3333", highlightthickness=2,
                                    relief="flat")
        self.input_field.grid(row=0, column=0, columnspan=6,
                              pady=(20, 15), padx=15, sticky="nsew")
        self.input_field.insert(0, "0")

        # --- Button Styling ---
        self.btn_font = ('Consolas', 14, 'bold')
        self.num_bg = "#1C1C1C"
        self.num_fg = "#FFFFFF"
        self.op_bg = "#FF3333"
        self.eq_bg = "#FF0000"
        self.eq_fg = "#FFFFFF"

        # Grid setup
        for i in range(7):
            master.grid_rowconfigure(i + 1, weight=1)
        for i in range(6):
            master.grid_columnconfigure(i, weight=1)

        # --- Buttons Layout ---
        buttons = [
            ('C', 1, 0), ('DEL', 1, 1), ('(', 1, 2), (')', 1, 3), ('π', 1, 4), ('e', 1, 5),
            ('sin', 2, 0), ('cos', 2, 1), ('tan', 2, 2), ('log', 2, 3), ('ln', 2, 4), ('√', 2, 5),
            ('7', 3, 0), ('8', 3, 1), ('9', 3, 2), ('/', 3, 3), ('^', 3, 4), ('exp', 3, 5),
            ('4', 4, 0), ('5', 4, 1), ('6', 4, 2), ('*', 4, 3), ('x²', 4, 4), ('%', 4, 5),
            ('1', 5, 0), ('2', 5, 1), ('3', 5, 2), ('-', 5, 3), ('Ans', 5, 4), ('=', 5, 5),
            ('0', 6, 0), ('.', 6, 1), ('+', 6, 2), ('abs', 6, 3), ('n!', 6, 4), ('deg/rad', 6, 5),
        ]

        for (text, r, c) in buttons:
            self.create_button(text, r, c)

    def create_button(self, text, row, col):
        bg = self.num_bg
        fg = self.num_fg
        if text in ['+', '-', '*', '/', '^', '%']:
            bg = self.op_bg
        elif text == '=':
            bg = self.eq_bg
            fg = self.eq_fg
        elif text in ['C', 'DEL']:
            bg = "#990000"  # Darker red for clear/delete

        btn = tk.Button(self.master, text=text, font=self.btn_font,
                        bg=bg, fg=fg,
                        activebackground="#FF4444", activeforeground="#FFFFFF",
                        relief='flat', bd=0,
                        command=lambda t=text: self.button_click(t))
        btn.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

    def button_click(self, char):
        try:
            if char == "C":
                self.expression = ""
                self.input_text.set("0")
            elif char == "DEL":
                self.expression = self.expression[:-1]
                self.input_text.set(self.expression if self.expression else "0")
            elif char == "=":
                result = str(self.safe_eval(self.expression))
                self.input_text.set(result)
                self.expression = result
            elif char == "π":
                self.expression += str(math.pi)
                self.input_text.set(self.expression)
            elif char == "e":
                self.expression += str(math.e)
                self.input_text.set(self.expression)
            elif char == "Ans":
                self.expression += self.input_text.get()
                self.input_text.set(self.expression)
            elif char == "√":
                self.expression += "math.sqrt("
                self.input_text.set(self.expression)
            elif char == "x²":
                self.expression += "**2"
                self.input_text.set(self.expression)
            elif char == "n!":
                self.expression += "math.factorial("
                self.input_text.set(self.expression)
            elif char == "abs":
                self.expression += "abs("
                self.input_text.set(self.expression)
            elif char == "deg/rad":
                # Toggle mode
                self.angle_mode = "DEG" if self.angle_mode == "RAD" else "RAD"
                messagebox.showinfo("Mode Changed", f"Angle mode: {self.angle_mode}")
            elif char in ["sin", "cos", "tan", "log", "ln", "exp"]:
                if char == "ln":
                    self.expression += "math.log("
                elif char == "log":
                    self.expression += "math.log10("
                elif char == "exp":
                    self.expression += "math.exp("
                else:
                    if self.angle_mode == "DEG":
                        self.expression += f"math.{char}(math.radians("
                    else:
                        self.expression += f"math.{char}("
                self.input_text.set(self.expression)
            else:
                if self.input_text.get() == "0" and char not in ['+', '-', '*', '/']:
                    self.expression = str(char)
                else:
                    self.expression += str(char)
                self.input_text.set(self.expression)
        except Exception as e:
            messagebox.showerror("Error", "Invalid Expression: " + str(e))
            self.expression = ""
            self.input_text.set("0")

    def safe_eval(self, expr):
        """Safe evaluation using math module."""
        return eval(expr, {"__builtins__": {}}, {"math": math, "abs": abs})


if __name__ == "__main__":
    root = tk.Tk()
    app = ScientificCalculatorApp(root)
    root.mainloop()
