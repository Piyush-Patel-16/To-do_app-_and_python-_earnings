def parse(feet_inches):
    parts = feet_inches.split(" ")
    feet = float(parts[0])
    inches = float(parts[1])
            
    return feet,inches

def convert(feet,inches):
    lenght = feet*12*2.54/100 + inches*2.54/100 
    return f"The lenght in meters :{lenght}"
