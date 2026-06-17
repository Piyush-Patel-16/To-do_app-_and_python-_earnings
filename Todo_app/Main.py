# print("Hello world")
# when ever we are writing a program we will follow input output workflow.

while True: 
    # True is boolean data type which is used to create infinite loop
    
    # it is not a good practice to have variable declaratipon inside the while loop because it will create a new variable every time the loop runs and it will consume more memory.
 
    user_action = input("Type add, show, edit, complete or exit:").strip()
    
    # The case where match case fails if we are using in operator
    
 
        
    #if "add" in user_action: # but this is having a problem 
    if user_action.startswith("add"):
        todo = user_action[4:].strip() + "\n"
            
        # file = open(fr"C:\Users\Aakash\Desktop\Ardit_Sulce Course - Copy\Todo_app\todos.txt","r")
           
        with open(fr"C:\Users\Aakash\Desktop\Ardit_Sulce Course\Todo_app\todos.txt","r") as file:
            todos= file.readlines()
            todos.append(todo)

         #file = open(fr"C:\Users\Aakash\Desktop\Ardit_Sulce Course - Copy\Todo_app\todos.txt","w")
            
        with  open(fr"C:\Users\Aakash\Desktop\Ardit_Sulce Course\Todo_app\todos.txt","w") as file:
            file.writelines(todos)
                


    elif user_action.startswith("show"):
            
         #file = open(fr"C:\Users\Aakash\Desktop\Ardit_Sulce Course\Todo_app\todos.txt","r")
            
        with open(fr"C:\Users\Aakash\Desktop\Ardit_Sulce Course\Todo_app\todos.txt","r") as file:
            todos = file.readlines()
            
            
        #new_todos = []
            
        #for item in todos:
                #new_item = item.strip('\n')
                #new_todos.append(new_item)
            
        for index , i in enumerate(todos,start=1): # todos to new_todos
            i = i.strip("\n")
            print(index ,".",i)
                
        # Or could have done new_todos = [item.strip("\n") for item in todos]
            
                
        # print("Hello",index,i)
          
        # index and i are variables and contain the last the last value that was contained by 
        # index and i and it gets printed
          
          
    elif user_action.startswith("exit"):
        break
        
    elif user_action.startswith("edit"):
        try:    
            
            number = int(user_action[5:])
            
            with open(fr"C:\Users\Aakash\Desktop\Ardit_Sulce Course\Todo_app\todos.txt","r") as file:
                todos = file.readlines()
    
                if number > len(todos):
                    print("Invalid number")
                
                else:
                
                    new_todo = input("Enter new todo:")
                    
                    todos[number-1] = new_todo+'\n'
                    
                    with open(fr"C:\Users\Aakash\Desktop\Ardit_Sulce Course\Todo_app\todos.txt","w") as file:
                        file.writelines(todos)
                        
        except ValueError:
            print("Your command is not valid")  
            continue 
           # user_action = input("Type add, show, edit, complete or exit:").strip()  ----------> using these line is not ideal    what we can use is opposite of break i.e continue
                      
                
    elif user_action.startswith("complete"):
        try:   
            complete_todo = int(user_action[9:])
            
            with open(fr"C:\Users\Aakash\Desktop\Ardit_Sulce Course\Todo_app\todos.txt","r") as file:
                todos = file.readlines()
                
            removed = todos.pop(complete_todo - 1)
            
            with open(fr"C:\Users\Aakash\Desktop\Ardit_Sulce Course\Todo_app\todos.txt","w") as file:
                file.writelines(todos)
                
            message = f"Todo {removed.strip("\n)")} was completed" 
            print(message)  
        except IndexError: 
            print("Enter a valid task number")   
            continue
                
    else:
            
        print("Invalid input")
                
            
    # CPOULD HAVE USED AYTHIBNG IN PLACE OF _ LIKE "default" OR "else" BUT _ IS USED TO INDICATE THAT IT IS A DEFAULT CASE.
        
print("Good bye!")

    #pop() removes the last item and returns it


# If we were to use False in place of True then pro,gram would not have run because False is used to create a loop which will not run at all.

# if were to put list in inside the loop then it will create a new list every time and we will not be able to store the todos in the list.
 
#user_prompt = "Enter a todo:"   

#todo1 = input(user_prompt)
#todo2 = input(user_prompt)
#todo3 = input(user_prompt)

#todos = [todo1,todo2,todo3]

#print(todos)
#print(type(user_prompt))
#print(type(todos))


# dir(str) # it will show all the methods of the string data type.

#help(str.method) # it will show the documentation of the string data type.