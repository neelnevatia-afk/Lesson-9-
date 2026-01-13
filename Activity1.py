attendance = float(input("Enter attendance percentage: "))
if attendance >= 75:
    print("Eligible for exam")
else:
    medical_reason = input("Was it for a medical reason? (y/n): ")
    if medical_reason.lower() == 'y':
        print("Eligible for exam")
    else:
        print("Not eligible for exam")