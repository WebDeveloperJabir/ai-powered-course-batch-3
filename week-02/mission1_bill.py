import sys

unit = int(input())
bill = 0

if unit < 0: 
    print("Error: Negative unit not allowed") 
    sys.exit()

if (unit > 0):
    bill += min(75, unit) * 5
    unit -= min(75, unit)
    print(f"1-75 Unit: {unit} * 5 = {bill}")
if (unit > 0):
    bill += min(125, unit) * 7
    unit -= min(125, unit)
    print(f"76-200 Unit: {unit} * 7 = {bill}")
if (unit > 0):
    bill += min(100, unit) * 8
    unit -= min(100, unit)
    print(f"201-300 Unit: {unit} * 8 = {bill}")
if (unit > 0):
    bill += unit * 10
    unit = 0
    print(f"Upto 300 Unit: {unit} * 10 = {bill}")

bill += 50 # Demand charge
print("Demand bill: 50 (fixed)")
bill += bill * 0.05 # VAT (5% of total bill)
print("VAT: 5% (Fixed)\n")

print(bill)