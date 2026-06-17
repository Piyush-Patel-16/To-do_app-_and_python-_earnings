try:
    length = float(input("Enter the length of rectangle: "))
    width = float(input("Enter the width of rectangle: "))
    if width == length:
       exit("That looks like a square.") 
    area = length * width
    print("Area of rectangle =", area)

except ValueError:
    print("Please enter a valid number.")