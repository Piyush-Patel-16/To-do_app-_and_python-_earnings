def get_todos(filepath):
    with open(filepath,"r") as file:
            todos_local = file.readlines()
    return todos_local

def write_todos(filepath,todos_arg):
    with  open(filepath,"w") as file:
            file.writelines(todos_arg)
            
# It is a good practice to organise your code by keeping all the functions in one file and program in one file
