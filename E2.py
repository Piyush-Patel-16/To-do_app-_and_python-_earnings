import csv

with open("CSV_folder/Weather.csv","r") as f:
    data = list(csv.reader(f))
    
city = input("Enter a city:")

for row in data:
   if row[0] == city:
       print(row[1])   