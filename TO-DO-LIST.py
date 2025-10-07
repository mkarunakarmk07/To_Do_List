To_Do_List=[]
##add new function
def Add_new():
    task=input("Enter a task:")
    To_Do_List.append({'task':task,'Status':['Pending']})
    print("New task added succusfully\n")



## View all Function
def View_all():
    print("Your to do list")
    if len(To_Do_List)==0:
        print('No pending task')
    else:
        for index,task in enumerate(To_Do_List):
            print(f'{index}:{task["task"],task["Status"]}')
    print('\n')

## Remove a task Function
def Remove_task():
    if len(To_Do_List)==0:
        print("List is Empty")
    else:
        try:
            search_index=int(input("Enter the task number that you want to Remove:"))-1
            if 0<=search_index<len(To_Do_List):
                removed_task=To_Do_List.pop(search_index)
                print(f'Task Removed:{removed_task}')
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid task number")
print('\n')


## Mark done Function
def Mark_done():
    if len(To_Do_List)==0:
        print("List is Empty")
    else:
        try:
            search_index=int(input("Enter the task number that you want to Makr as completed:"))-1
            if 0<=search_index<len(To_Do_List):
                To_Do_List[search_index]['Status']="Done"
                print(f"Task{To_Do_List[search_index]['task']}has been marked as done")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid task number")
print("\n")

def menu():
    print("** Main Menu **")
    print('1.Add New Task')
    print('2.View all Task')
    print('3.Remove a Task')
    print("4.Mark as completed")
    print("5.Exit")
    choice=input("Enter your choice:")
    if choice=="1":
        Add_new()
    elif choice=="2":
        View_all()
    elif choice=="3":
        Remove_task()
    elif choice=="4":
        Mark_done()
    elif choice=="5":
        print("Exiting the application")
        exit()
    else:
        print("Please Enter valid input!")

menu()