waiting_list =["Zyan Khan","Pratham","Saksham"]

for index , i in (enumerate(sorted(waiting_list),start = 1)):
    row = f"{index}.{i.capitalize()}"
    print(row)
    
# sorted is a fucntion
# Where as sorted is also a method used on a list as list.sort()