import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Tkinter Calculator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)

        self.expression = ""

        # Display
        self.display = tk.Entry(
            root, font=("Arial", 24), borderwidth=2, relief="solid", justify="right"
        )
        self.display.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

        # Buttons
        button_frame = tk.Frame(root)
        button_frame.pack()

        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"],
        ]

        for row in buttons:
            row_frame = tk.Frame(button_frame)
            row_frame.pack(expand=True, fill="both")
            for char in row:
                btn = tk.Button(
                    row_frame,
                    text=char,
                    font=("Arial", 18),
                    command=lambda c=char: self.on_button_click(c)
                )
                btn.pack(side="left", expand=True, fill="both", padx=2, pady=2)

        # Clear button
        clear_btn = tk.Button(
            root,
            text="Clear",
            font=("Arial", 18),
            bg="#ff6666",
            command=self.clear
        )
        clear_btn.pack(fill="both", padx=10, pady=10)

    def on_button_click(self, char):
        if char == "=":
            try:
                result = str(eval(self.expression))
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, result)
                self.expression = result
            except Exception:
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, "Error")
                self.expression = ""
        else:
            self.expression += char
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, self.expression)

    def clear(self):
        self.expression = ""
        self.display.delete(0, tk.END)


# Run the calculator
root = tk.Tk()
Calculator(root)
root.mainloop()