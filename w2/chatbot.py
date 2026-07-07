import os
import pandas as pd

# Create folders
folders = ["Customer", "Employee", "Loan"]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

# -------------------- Customer --------------------
customer = pd.DataFrame({
    "Name": ["Alish", "Ram", "Hari", "Shyam"],
    "Account": [1001, 1002, 1003, 1004],
    "Balance": [50000, 75000, 25000, 90000]
})

customer.to_excel("Customer/customer.xlsx", index=False)

# -------------------- Employee --------------------
employee = pd.DataFrame({
    "Name": ["Bikash", "Sita", "Rita"],
    "Salary": [45000, 60000, 55000],
    "Department": ["IT", "Finance", "HR"]
})

employee.to_excel("Employee/employee.xlsx", index=False)

# ----------------- Loan -----------------
loan = pd.DataFrame({
    "Name": ["Alish", "Ram", "Hari"],
    "Loan": [200000, 500000, 100000],
    "Status": ["Approved", "Pending", "Approved"]
})

loan.to_excel("Loan/loan.xlsx", index=False)

print("Folders and Excel files created successfully.")