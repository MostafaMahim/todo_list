import json

#read the task from the file
def load_tasks():
    try:
     with open("tasks.json","r") as file:
        return json.load(file)
    except FileNotFoundError:
        return []


#write tasks into the file
def save_tasks(tasks):
    with open("tasks.json","w") as file:
        json.dump(tasks,file)


#show us the tasks
def show_tasks(tasks):
    if not tasks:
        print("No task yet...")
        print("-"*10)
        return
    
    for number,task in enumerate(tasks,start=1):
        if task["done"]:
            mark = "x"
        else:
            mark = " "
        print(f"{number}. [{mark}] {task['title']}") 
           


#add a task from user
def add_tasks():
    title = input("add a task please...").strip()
    
    if not title:
        print("Title can not be empty...")
        return
    
    tasks.append({"title":title,"done": False})
    save_tasks(tasks)
    print(f"added: {title}")



#mark completed task 
def mark_done(tasks):
    show_tasks(tasks)
    if not tasks:
        return []
    
    try:
        task_number = int(input("Task number to be completed......  "))
        
        if task_number < 1:
            print("Please choose a number from the list")
            return
        
        task = tasks[task_number - 1]
        task['done'] = True
        save_tasks(tasks)
        print(f"Marked as done: {task['title']}")
        
        
        
    except ValueError:
        print("Please enter a number.")
    except IndexError:
        print("There is no task with that number.")
        
    
#delete a task if you want

def delete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return []
    
    try:
        number = input("please type a number which one you want to delete")
        
        if number < 1:
            print("please choose a number from the list")
            return
        
        removed = tasks.pop(number)
        save_tasks(tasks)
        print(f"deleted: {removed['title']}")
    
    except ValueError:
        print("Please enter a number.")
    except IndexError:
        print("There is no task with that number.")
    
    
    



# ---- Program starts here ----
tasks = load_tasks()

while True:
    print("\n1. View tasks")
    print("2. Add task")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Choose 1-5: ")
    print("You chose:", choice)
    
    
    if choice == "1":
        show_tasks(tasks)
    elif choice == "2":
        add_tasks()
    elif choice == "3":
        mark_done(tasks)
    elif choice == "4":
        delete_task(tasks)
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, please choose 1-5.")