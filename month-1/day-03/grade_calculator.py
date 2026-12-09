try:
    marks = float(input("Enter student marks: "))
except ValueError:
    print("Please enter a number.")
    raise SystemExit #this is a string input, so we need to convert it to float for calculations

if marks <0 or marks >100:
    print("Invalid marks")  
elif marks >= 80:
    print("Grade A")
elif marks >= 65:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Need Work")