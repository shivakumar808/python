todo_list=[]

def add_task():
    task=input("Enter a task:")
    todo_list.append({"Task":task,"Status":"Pending"})
    print("New Task Added Successfully")
    print(todo_list)

def view_task():
    if(len(todo_list)==0):
        print("No Pending Tasks")
    for i in range(len(todo_list)):
        print(f"{i+1}.{(todo_list[i])["Task"]} --- {(todo_list[i])["Status"]}")

def remove_task():
    if(len(todo_list)==0):
        print("List is empty")
    else:
        try:
            task=int(input("Enter the task number that you want to remove: "))
            if 0<=task-1<len(todo_list):
                todo_list.pop(task-1)
            else:
                print("Invalid Task number")

        except ValueError:
            print("Please Enter a Valid Task Number")

def mark_done():
    if(len(todo_list)==0):
        print("List is empty")
    else:
        try:
            task=int(input("Enter the task number that you want to mark as complete: "))
            if 0<=task-1<len(todo_list):
                (todo_list[task-1])["Status"]="Done"
                print(f"Task {(todo_list[task-1])["Task"]} has been marked as Done")
            else:
                print("Invalid Task number")

        except ValueError:
            print("Please Enter a Valid Task Number")

def menu():
    while(True):
        print("==============")
        print("|| Main Menu ||")
        print("==============")
        print("\n1.Add a New Task")
        print("2.View All Tasks")
        print("3.Remove a Task")
        print("4.Mark a Task as Completed")
        print("5.Exit")

        choice=input("Enter your choice:")
        if(choice=="1"):
            add_task()
        elif(choice=="2"):
            view_task()
        elif(choice=="3"):
            remove_task()
        elif(choice=="4"):
            mark_done()
        elif(choice=="5"):
            print("Exiting the application")
            exit()
        else:
            print("Invalid choice! Try again")

menu()