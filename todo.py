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
        print("Coming soon")
    elif choice == "4":
        print("Coming soon")
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, please choose 1-5.")