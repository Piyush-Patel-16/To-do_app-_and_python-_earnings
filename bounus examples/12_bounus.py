import statistics
def get_average(file_name:str):
    data_2 = []
    with open(f"files/{file_name}","r") as f:
        data = f.readlines()
        data.pop(0)
        
    for i in data:
        i = i.strip("\n")
        i = float(i)
        data_2.append(i)
        
    return (statistics.mean(data_2))

average = get_average("data.txt")
print(average)




# Another Version of the code is :



def get_average():
    with open("files/data.txt", "r") as file:
        data = file.readlines()

    values = data[1:]
    values = [float(i) for i in values]

    average_local = sum(values) / len(values)
    return average_local

average = get_average()
print(average)


