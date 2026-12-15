# Parking Allotment System (Capacity: 50)
capacity = 50
parking_number = int(input("Enter the vehicle parking number: "))

if 1 <= parking_number <= capacity:
    print(f"Welcome! Parking slot #{parking_number} is allotted to your vehicle.")
elif parking_number > capacity:
    print("Parking is full! Please go to the next slot.")
else:
    print("Invalid parking number.")
