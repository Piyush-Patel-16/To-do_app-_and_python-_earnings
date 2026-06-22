def convert(feet_inches):
    in_meters = 0
    lenght = feet_inches.split(" ")
    for i in lenght:
        if i == lenght[0]:
            feet = (float(i)* 12*2.54)/100
            in_meters += feet
        else:
            inches = (float(i)*2.54/100)
            in_meters += inches
    return  in_meters  
#f"{feet} and {inches} in_meters :{in_meters}"

feet_inches = input("Enter feet and inches:")

result = convert(feet_inches)

if result < 1:
    print("kid is too samll.")
else:
    print("Kid can use the slide.")
    
    
# The above function is doing two jobs at the saem time that is converting sting into float anf into meters

# so to solve it

from module.functions import parse,convert

f,i = parse(feet_inches)
print("fi",f,i)
result = convert(f,i)

if result < 1:
        print("kid is too samll.")
else:
    print("Kid can use the slide.")