file_list = ["a.txt",'b.txt','c.txt']

for i in file_list:
    f = open(fr"C:\Users\Aakash\Desktop\Ardit_Sulce Course - Copy\coding excercise\{i}","r")
    contents = f.read()
    print(contents)
    f.close()
    
    