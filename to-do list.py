tasks=[]

def show_menu():
    print("----------------")
    print("1.Add")
    print("2.View")
    print("3.Delete")
    print("4.Exit")

def add_tasks():
    task=input("Enter the task: ")
    tasks.append(task)
    print(f"Task added Successfully")

def view_tasks():
    if not tasks:
        print("No tasks added yet")
    else:
        print("Your Tasks\n")
        for i,t in enumerate(tasks,start=1):
            print(f"{i}.{t}")

def delete_tasks():
    if not tasks:
        print("No tasks to delete")
        return
    view_tasks()
    try:
        num=int(input("Enter the task you want to delete: "))
        if(1 <= num <= len(tasks)):
            removed=tasks.pop(num-1)
            print("Task removed")
        else:
            print("Invalid Tasks")
    except ValueError:
        print("Invalid Number")



def main():
    while True:
        show_menu()
        choice=int(input("Enter the operation u want to perform:"))
        if choice == 1:
            add_tasks()
        elif choice == 2:
            view_tasks()
        elif choice == 3:
            delete_tasks()
        elif choice == 4:
            print("Bye!! Have a Productive dayy!!")
        else:
            print("Invalid number")
            
            


main()
