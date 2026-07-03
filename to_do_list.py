# to do list
print("""
==========================
      TO-DO LIST APP
==========================
""")

task_list = []

def add_task():
    task_dict = {}
    add = input("Enter your task name: ")
    print("Task added successfully ✅\n")
    task_dict.update({"task": add, "completed": False})
    task_list.append(task_dict)
while True:
    print("""
        1. Add a task
        2. view task
        3. completed task
        4. delete task
        5. exit task
        """)

    choice = input("Enter your menu(1/2/3/4/5): ")
#Add task
    if choice == "1":
        add_task()
        
#view task
    elif choice == "2":
      if not task_list:
        	print("No task available\n")
      else:
	      for number, task in enumerate(task_list, start=1):
	          if task["completed"]:
	              print(f"{number}. [✅] {task['task']}")
	          else:
	              print(f"{number}. [ ] {task['task']}")
	              
#completed task
    elif choice == "3":
        completed_task = int(input("which task have you completed?"))
        if not task_list or not (1 <= completed_task <= len(task_list)):
        	print("No task available\n")
        else:
	        index = completed_task - 1
	        task_list[index]["completed"] = True
	
	        for number, task in enumerate(task_list, start=1):
	            if task["completed"]:
	                print(f"{number}. [✅] {task['task']}")
	            else:
	                print(f"{number}. [ ] {task['task']}")
	               
#delete task
    elif choice == "4":
        if not task_list:
        	print("No task available\n")
        else:
        	for number, item in enumerate(task_list, start=1):
        	   print(number, item["task"])
        	delete_task = int(input("Which task do you want to delete? "))

	        if 1 <= delete_task <= len(task_list):
	            task_list.pop(delete_task - 1)
	            print("Task deleted successfully ✅\n")
	        else:
	            print("Invalid task number.\n")
	       
#Exit task	      
    elif choice == "5":
        print("Thank you for using the To-Do List App.")
        break
    else:
        print("Invalid choice")
