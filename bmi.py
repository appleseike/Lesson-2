weight = float(input("Enter weight"))
height =float(input("Enter height"))
meter = height/100
bmi=weight/(meter**2)
if bmi <16.5:
    print("Severely underweight")
elif bmi <20.5:
    print("Average weight")
elif bmi <30:
    print("Overweight")
else :
    print("Obese")