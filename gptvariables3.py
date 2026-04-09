# Salary Calculator

print("Salary Calculator")

hours_worked = float(input("Enter hours worked: "))
hourly_rate = float(input("Enter hourly rate: "))

gross_salary = hours_worked * hourly_rate

tax = gross_salary * 0.1  # 10% tax
net_salary = gross_salary - tax

print("Gross Salary:", gross_salary)
print("Tax Deducted:", tax)
print("Net Salary:", net_salary)