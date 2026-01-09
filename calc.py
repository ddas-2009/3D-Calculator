import tkinter as tk
import math

#window
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("380x580")
root.resizable(False, False)
root.configure(bg="#1B1F2A")

expression = ""

#canvas_bg
canvas = tk.Canvas(root, width=380, height=580, bg="#1B1F2A", highlightthickness=0)
canvas.pack()

def rounded_rect(x1, y1, x2, y2, r, color):
    canvas.create_polygon(
        x1+r, y1, x2-r, y1, x2, y1,
        x2, y1+r, x2, y2-r, x2, y2,
        x2-r, y2, x1+r, y2, x1, y2,
        x1, y2-r, x1, y1+r, x1, y1,
        smooth=True, fill=color, outline=""
    )

#shadow
rounded_rect(55, 60, 345, 540, 35, "#000000")
# Body
rounded_rect(45, 50, 335, 530, 35, "#2b2b2b")

#calculator frame
calc = tk.Frame(root, bg="#2b2b2b")
calc.place(x=65, y=65, width=250, height=450)

#display
display = tk.Entry(
    calc,
    font=("Consolas", 18),
    bg="#708c5d",
    fg="black",
    bd=6,
    relief="sunken",
    justify="right"
)
display.pack(fill="x", pady=(10, 14), ipady=8)

#logic
def press(k):
    global expression
    expression += str(k)
    display.delete(0, tk.END)
    display.insert(tk.END, expression)

def clear_entry():
    global expression
    expression = ""
    display.delete(0, tk.END)

def all_clear():
    global expression
    expression = ""
    display.delete(0, tk.END)

def backspace():
    global expression
    expression = expression[:-1]
    update_display()

def all_clear():
    global expression
    expression = ""
    update_display()

def update_display():
    display.set(expression if expression else "0")

def calculate():
    global expression
    try:
        expression = str(eval(expression))
        display.delete(0, tk.END)
        display.insert(tk.END, expression)
    except:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")
        expression = ""

def scientific(func):
    global expression
    try:
        v = float(expression)
        if func == "sin": r = math.sin(math.radians(v))
        elif func == "cos": r = math.cos(math.radians(v))
        elif func == "tan": r = math.tan(math.radians(v))
        elif func == "log": r = math.log10(v)
        elif func == "ln": r = math.log(v)
        elif func == "sqrt": r = math.sqrt(v)
        elif func == "square": r = v ** 2
        expression = str(r)
        display.delete(0, tk.END)
        display.insert(tk.END, expression)
    except:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")
        expression = ""

#button class
class RoundButton(tk.Canvas):
    def __init__(self, parent, text, command, bg, fg="white"):
        super().__init__(parent, width=52, height=38, bg=parent["bg"], highlightthickness=0)
        self.command = command
        self.create_rounded(bg)
        self.create_text(26, 19, text=text, fill=fg, font=("Arial", 10))
        self.bind("<Button-1>", lambda e: self.command())

    def create_rounded(self, color):
        r = 12
        self.create_polygon(
            r,0, 52-r,0, 52,0, 52,r, 52,38-r, 52,38,
            52-r,38, r,38, 0,38, 0,38-r, 0,r, 0,0,
            smooth=True, fill=color, outline=""
        )

#button grid
grid = tk.Frame(calc, bg="#2b2b2b")
grid.pack()

def place(btn, r, c):
    btn.grid(row=r, column=c, padx=6, pady=6)

#top controls
place(RoundButton(grid, "CLR", clear_entry, "#6e6e6e"), 0, 2)
place(RoundButton(grid, "AC", all_clear, "#b00020"), 0, 3)

#basic operators
place(RoundButton(grid, "+", lambda: press("+"), "#D17513"), 6, 3)
place(RoundButton(grid, "-", lambda: press("-"), "#D17513"), 5, 3)
place(RoundButton(grid, "/", lambda: press("/"), "#D17513"), 3, 3)
place(RoundButton(grid, "*", lambda: press("*"), "#D17513"), 4, 3)


#scientific part
place(RoundButton(grid, "sin", lambda: scientific("sin"), "#3c3c3c"), 1, 0)
place(RoundButton(grid, "cos", lambda: scientific("cos"), "#3c3c3c"), 1, 1)
place(RoundButton(grid, "tan", lambda: scientific("tan"), "#3c3c3c"), 1, 2)
place(RoundButton(grid, "√", lambda: scientific("sqrt"), "#3c3c3c"), 1, 3)

place(RoundButton(grid, "log", lambda: scientific("log"), "#3c3c3c"), 2, 0)
place(RoundButton(grid, "ln", lambda: scientific("ln"), "#3c3c3c"), 2, 1)
place(RoundButton(grid, "x²", lambda: scientific("square"), "#3c3c3c"), 2, 2)
place(RoundButton(grid, "π", lambda: press(str(math.pi)), "#3c3c3c"), 2, 3)

#numbers & ops
keys = [
    ("7",3,0), ("8",3,1), ("9",3,2), 
    ("4",4,0), ("5",4,1), ("6",4,2), 
    ("1",5,0), ("2",5,1), ("3",5,2), 
    ("0",6,0), (".",6,1), ("=",6,2), 
]

for t,r,c in keys:
    cmd = calculate if t=="=" else lambda x=t: press(x)
    color = "#007acc" if t=="=" else "#3c3c3c"
    place(RoundButton(grid, t, cmd, color), r, c)

#keyboard input
def key(e):
    #numbers&ops
    if e.char.isdigit() or e.char in "+-*/.":
        press(e.char)
    elif e.keysym == "Return":
        calculate()
    elif e.keysym == "BackSpace":
        backspace()
    elif e.keysym == "Delete":
        all_clear()

root.bind("<Key>", key)
root.mainloop()
