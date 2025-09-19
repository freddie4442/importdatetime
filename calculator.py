import tkinter as tk

# Button click handler
def click(button_text):
     current = entry_var.get()
     if button_text == "=":
          try:
               result = str(eval(current))
               entry_var.set(result)
          except:
               entry_var.set("Error")
     elif button_text == "c":
          entry_var.set("")  # clear display
     else:
          entry_var.set(current + button_text)

# Create  main window

root = tk.Tk()
root.title("Calculator")
root.geometry("320x420")
root.config(bg="#1e1e1e")  # Dark background


entry_var = tk.StringVar()
# Display
entry = tk.Entry(
     root,
     textvariable=entry_var,
     font=("Arial", 24),
     bd=0,
     bg="#2d2d2d",
     fg="white",
     insertbackground="white",
     relief="flat",
     justify="right"
)
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)


# Buttons colors
btn_bg = "#333333"
btn_fg = "white"
op_bg = "#fe9505"


# Buttons layout 
buttons = [
     ["7", "8", "9", "/"],
     ["4", "5", "6", "*"],
     ["1", "2", "3", "-"],
     ["0", "c", "=", "+"]
]

frame = tk.Frame(root, bg="#1e1e1e")
frame.pack()


for row in buttons:
     row_frame = tk.Frame(frame, bg="#1e1e1e")
     row_frame.pack(expand=True, fill="both")
     for btn in row:
          color = op_bg if btn in ["+", "-", "*", "/", "="] else btn_bg
          b = tk.Button(
               row_frame,
               text=btn,
               font=("Times New Roman ", 18, "bold"),
               height=2,
               width=5,
               bg=color,
               fg=btn_fg,
               bd=0,
               relief="flat",
               activebackground="#555555",
               activeforeground="white",
               command=lambda t=btn: click(t)
          )
          b.pack(side="left", expand=True, fill="both", padx=2, pady=2)

root.mainloop()

    
        
            



          
