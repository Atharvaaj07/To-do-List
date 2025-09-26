print(" Atharva Jagnade ")
print("1. Add task in list")
print("2. View tasks in list")
print("3. Remove tasks from list")
print("4. Exit")
to_do_list=[]
while True:
    choice=int(input("Enter your choice(1-4): "))
    if choice==1:
        task=input("Enter the task you want to add: ")
        to_do_list.append(task)
        print(f'Task "{task}" added to the list.')
    elif choice==2:
        if not to_do_list:
            print("No tasks in the list.")
        else:
            print("Tasks in the list: ")
            for idx,task in enumerate(to_do_list,start=1):
                print(f"{idx}. {task}")
    elif choice==3:
        if not to_do_list:
            print("No tasks to remove.")
        else:
            task_num=int(input("Enter the task number to remove: "))
            if 1<=task_num<=len(to_do_list):
                remove_task=to_do_list.pop(task_num-1)
                print(f'Task "{remove_task}" removed from the list.')
            else:
                print("Invalid task number.")
    elif choice==4:
            print("Executed Successfully.\nTHANK YOU!!!!")
            break
    else:
            print("Invalid choice . Please select the choices between 1-4.")