"""Enter bill amount: 43.21
Percentage to tip: 18
Number of people: 2"""

b = float(input("Enter the bill amount >.. "))
t = float(input("Enter the percentage tip >.. "))
p = float(input("Emnter the no of people >.. "))

print(f"""tip ammout = {(b*t)/100}
total amount = {b + (b*t)/100}


tip per person = {((b*t)/100)/p}
total per person = {(b + ((b*t)/100))/p}""")