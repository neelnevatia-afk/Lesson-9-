uc=float(input("Enter the amount of units of electricity consumed: "))
if uc<=50:
    bill=uc*2.6+25
elif uc>50 and uc<=100:
    bill= uc *3.25+35
elif uc>100 and uc<=200:
    bill= uc *5.26+45
else:
    bill= uc *8.45+75
print("The total electricity bill is:",bill)