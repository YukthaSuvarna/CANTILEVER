import tkinter as tk
from tkinter import messagebox 
from logic import add_inc, add_exp, get_balance
from charts import show_charts


BG_COLOR = "#f0f4ff"
BTN_COLOR = "#ffebf0" 
BTN_TEXT = "#5e548e" 

def on_add_inc():
    amount = entry.get()
    try:
        add_inc(float(amount))
        messagebox.showinfo("Success", "Income added successfully!")
    except:
        messagebox.showerror("Error", "Please enter a valid amount.")
    entry.delete(0, tk.END)

def on_add_exp():
    amount = entry.get()
    try:
        add_exp(float(amount))
        messagebox.showinfo("Success", "Expense added successfully")
    except:
        messagebox.showerror("Error", "please enter a valid expense")
    entry.delete(0, tk.END)

def on_show_bal():
    balance = get_balance()
    messagebox.showinfo("Current Balance", f"Your current balance is: {balance:.2f}")


root = tk.Tk()
root.title("Finance Tracker System")
root.geometry("400x400")
root.configure(bg=BG_COLOR)

label = tk.Label(root, text = "Enter the Amount", font = ("Times new Roman", 16), bg=BG_COLOR, fg = BTN_TEXT)
label.pack(pady=10)

entry = tk.Entry(root, font=("Times new Roman", 14))
entry.pack(pady=5)

btn_income = tk.Button(root, text="Add Income", command=on_add_inc, bg=BTN_COLOR, fg=BTN_TEXT, font=("Times new Roman", 14))
btn_income.pack(pady=10)

btn_expense = tk.Button(root, text="Add Expense", command=on_add_exp, bg=BTN_COLOR, fg=BTN_TEXT, font=("Times new Roman", 14))
btn_expense.pack(pady=10)

btn_balance = tk.Button(root, text="Show Balance", command=on_show_bal, bg=BTN_COLOR, fg=BTN_TEXT, font=("Times new Roman", 14))
btn_balance.pack(pady=10)

btn_charts = tk.Button(root, text="Show Charts", command=show_charts, bg=BTN_COLOR, fg=BTN_TEXT, font=("Times new Roman", 14))
btn_charts.pack(pady=10)

root.mainloop()
