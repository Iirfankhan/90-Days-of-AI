km = input("Enter the distance in KM: ") #this is a string input, so we need to convert it to float for calculations
miles = float(km)*0.621371 #this is the conversion formula from KM to Miles
print(f"{km} KM is equal to {miles: .2f} Miles") # {miles: .2f} formats the miles to 2 decimal places
