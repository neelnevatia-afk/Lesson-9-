print("Chose your vehicle car or bike,(1/2)")
vehicle = input()
if vehicle == '1':
    car_type = input("Enter car type sedan or suv:,(1/2)")
    if car_type == '1':
        print("You Chose a sedan car")
    elif car_type == '2':
        print("You Chose a suv")
else:
    if vehicle == '2':
        bike_type = input("Enter bike type sports or cruiser:,(1/2)")
        if bike_type == '1':
            print("You Chose a sports bike")
        elif bike_type == '2':
            print("You Chose a cruiser bike")