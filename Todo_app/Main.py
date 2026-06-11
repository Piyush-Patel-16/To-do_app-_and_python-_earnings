# print("Hello world")
# when ever we are writing a program we will follow input output workflow.

user_prompt = "Enter a todo:"
todo_list = []
while True: 
    # True is boolean data type which is used to create infinite loop
    
    # it is not a good practice to have variable declaratipon inside the while loop because it will create a new variable every time the loop runs and it will consume more memory.
 
    user_action = input("Type add, show, edit, complete or exit:").strip()
    
    match user_action:
        
        case "add":
            todo = input(user_prompt)
            todo_list.append(todo)
            
        case "show"|"display":
            for index , i in enumerate(todo_list,start=1):
                print(index ,".",i)
                
          # print("Hello",index,i)
          
          # index and i are variables and contain the last the last value that was contained by 
          # index and i and it gets printed
          
          
        case "exit":
            break
        
        case "edit":
            number = int(input("Number of the todo to edit:"))
            if number > len(todo_list):
                print("Invalid number")
            else:
                print(todo_list[number -1])
                new_todo = input("Enter new todo:") 
                todo_list[number - 1] = new_todo
                
        case "complete":
            task_number = int(input("Enter the number todo completed:"))
            todo_list.pop(task_number-1)
            print(task_number)
          
        case _:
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