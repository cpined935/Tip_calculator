print("Welcome to the tip calculator!")
bill = float(input("What was the total bill?\n"))
tip = int(input("How much tip would you like to leave: 10, 12, 15?\n"))
people = int(input("How many people are splitting the bill?\n"))

total = ((bill + (bill * (tip/100))) / people)
grand_total = round(total, 2)
print(f"Each person should pay ${grand_total:.2f}.")