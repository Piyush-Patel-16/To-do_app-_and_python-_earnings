def cubic_meter(liters):
    cm = liters/1000
    return cm

liter = float(input("Enter the amount of liter is to be converted:"))

print(cubic_meter(liter))