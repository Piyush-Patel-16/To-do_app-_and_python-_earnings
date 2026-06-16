Enter_Date = input("Enter the date:(DD/MM/YYYY):")
Date = Enter_Date
Mood_rating = input("Enter your mood rating (0 - 10) :")
content = input("Let your thoughts flow:\n")


with open(fr"../journal/{Date}.txt","w") as file:
    print("Start writing below:")
    file.write(Mood_rating+"\n")
    file.write(content)