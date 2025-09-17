import tkinter as tk
from datetime import date
import calendar

def days_in_month(year, month):
    """Return number of days in a given month/year"""
    return calendar.monthrange(year, month)[1]

def calculate_age():
    try:
        # Get input
        y, m, d =map(int, entry.get().split("-")) # Expecting YYYY-MM-DD
        birthdate = date(y, m, d)
        today = date.today()

        if birthdate > today:
            result_label.config(text="Birthdate cannot be in the future. ")
            return
        years = today.year - birthdate.year
        months = today.month - birthdate.month
        days = today.day - birthdate.day
        # Fix negative days
        if days < 0:
            prev_month = today.month - 1 if today.month > 1 else 12
            prev_year = today.year if today.month > 1 else today.year -1
            days += days_in_month(today.year, prev_month) 
            months -= 1
            # Fix negative months
            if months < 0:
                months += 12
                years -= 1
        result_label.config(text=f"you are {years} years, {months} months {days} days old.")
    except Exception:
            result_label.config(text="Enter date as YYYY-MM-DD")

# GUI setup
root = tk.Tk()
root.title("Age Calculator")
root.geometry("350x150")

tk.Label(root, text="Enter your birth date (YYYY-MM-DD):").pack(pady=5)
entry = tk.Entry(root)
entry.pack(pady=5)

tk.Button(root, text="Calculate Age",command=calculate_age).pack(pady=5)

result_label =tk.Label(root, text="", font=("Arial", 11))
result_label.pack(pady=10)

root.mainloop()

