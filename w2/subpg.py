import os
import pandas as pd
import tkinter as tk

# -------------------- LOAD FUNCTIONS --------------------

def load_customer():
    df = pd.read_excel("Customer/customer.xlsx")
    df.columns = df.columns.str.lower()
    return df.set_index("name").to_dict(orient="index")

def load_employee():
    df = pd.read_excel("Employee/employee.xlsx")
    df.columns = df.columns.str.lower()
    return df.set_index("name").to_dict(orient="index")

def load_loan():
    df = pd.read_excel("Loan/loan.xlsx")
    df.columns = df.columns.str.lower()
    return df.set_index("name").to_dict(orient="index")

# -------------------- CUSTOMER AGENT --------------------

def customer_agent(question):
    data = load_customer()
    
    for name in data:
        if name.lower() in question:
            if "balance" in question:
                return f"{name.title()}'s Balance = {data[name]['balance']}"
            
            if "account" in question:
                return f"{name.title()}'s Account = {data[name]['account']}"
                
    return "Customer not found."

# -------------------- EMPLOYEE AGENT --------------------

def employee_agent(question):
    data = load_employee()
    
    for name in data:
        if name.lower() in question:
            if "salary" in question:
                return f"{name.title()}'s Salary = {data[name]['salary']}"
            
            if "department" in question:
                return f"{name.title()}'s Department = {data[name]['department']}"
                
    return "Employee not found."

# -------------------- LOAN AGENT --------------------

def loan_agent(question):
    data = load_loan()
    
    for name in data:
        if name.lower() in question:
            if "loan" in question:
                return f"{name.title()}'s Loan = {data[name]['loan']}"
            
            if "status" in question:
                return f"{name.title()}'s Status = {data[name]['status']}"
                
    return "Loan record not found."

# -------------------- ROUTER AGENT --------------------

def router():
    question = entry.get().lower()
    
    if "balance" in question or "account" in question:
        answer = customer_agent(question)
    elif "salary" in question or "department" in question:
        answer = employee_agent(question)
    elif "loan" in question or "status" in question:
        answer = loan_agent(question)
    else:
        answer = "I don't know which agent should answer."
        
    result.config(text=answer)

# -------------------- GUI --------------------

root = tk.Tk()
root.title("Bank Multi-Agent Chatbot")
root.geometry("500x250")

tk.Label(root, text="Ask a Question").pack(pady=10)

entry = tk.Entry(root, width=50)
entry.pack()

tk.Button(root, text="Ask", command=router).pack(pady=10)

result = tk.Label(root, text="", font=("Arial", 12))
result.pack(pady=20)

root.mainloop()