bill = input("Enter the total bill amount: ") #this is a string input, so we need to convert it to float for calculations
tips = input("Enter the tip percentage you would like to give: ") #this is a string input, so we need to convert it to float for calculations
tip_amount = float(bill)*float(tips)/100 #this is the calculation to find the tip amount based on the total bill and tip percentage
total_bill = float(bill)+tip_amount #this is the calculation to find the total bill
people = input("Enter the number of people to split the bill: ") #this is a string input, so we need to convert it to float for calculations
split_amount = float(total_bill)/float(people) #this is the calculation to split the bill amount among the number of people
print(f"tip amount: {tip_amount: .2f}") # {tip_amount: .2f} formats the tip amount to 2 decimal places
print(f"total bill amount:{total_bill: .2f}") # {total_bill: .2f} formats the total bill to 2 decimal places
print(f"Each person should pay: {split_amount: .2f}") # {split_amount: .2f} formats the split amount to 2 decimal places    