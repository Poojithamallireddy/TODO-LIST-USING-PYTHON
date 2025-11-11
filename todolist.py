print("Welcome to the To Do List")
print("...............................")
todo_list=[]

menu ="Select option (1. Add Task, 2. View Tasks, 3. Remove Task, 4. Exit): "
while True:
    choice=input(menu)
    if choice=="1":
      task=input("Enter the task:")
      todo_list.append(task)
      print(task+ "added successfully.")
    elif choice =="2":
        if len(todo_list)==0:
            print(" Your todo_list is empty")
        else:
            print("\n Your todo list")
            for i, task in enumerate(todo_list,1):
                print(i,".",task)
    elif choice=="3":
        if len(todo_list)==0:
            print("your list is empty")
        else:
            print("your tasks")
            for i, task in enumerate(todo_list,1):
              print(i,".",task)
            try:
              task_num=int(input("Enter the task number to remove:"))
              removed_task=todo_list.pop(task_num-1)
              print("'" + removed_task + "' has been removed.")
            except:
                print(ValueError,IndexError)
    elif choice=="4":
        print("good bye,have a nice day")
        break
    else:
        print("invaid choice try again later")
            
            
        
         
    
    