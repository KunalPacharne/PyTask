#sample_taskinfo_list = ["task_id","title","description","priority","status","due date","completed date","tags","notes"]
from datetime import date
task_list = []
def create_task():

    task_id = input("Enter Task ID:")
    title = input("Enter title:")
    decsription = input("Enter description:")
    priority = input("Enter priority:")
    status = input("Enter status:")
    due_date = input("Enter due date:")
    completed_date = input("Enter Completion date:")
    tags = input("Enter tags:")
    notes = input("Enter notes:")
    print("\n")
    task_infolist = [task_id,title,decsription,priority,status,due_date,completed_date,tags,notes]
    task_list.append(task_infolist)

    return task_infolist

def view_all_task():
    for i in range(len(task_list)):
        print(f"{i+1}.{task_list[i][1]}")
        
class task:

    def __init__(self,taskinfo_list):
        self.taskid = taskinfo_list[0]
        self.title = taskinfo_list[1]
        self.description = taskinfo_list[2]
        self.priority = taskinfo_list[3]
        self.status = taskinfo_list[4]
        self.due_date = taskinfo_list[5]
        self.complete_date = taskinfo_list[6]
        self.tags = taskinfo_list[7]
        self.notes = taskinfo_list[8]

    def view_task(self,taskinfo_list):
        print(f"Task ID : {taskinfo_list[0]}")
        print(f"Title : {taskinfo_list[1]}")
        print(f"Description : {taskinfo_list[2]}")
        print(f"Priority : {taskinfo_list[3]}")
        print(f"Status : {taskinfo_list[4]}")
        print(f"Due Date : {taskinfo_list[5]}")
        print(f"Completion Date : {taskinfo_list[6]}")
        print(f"Tags : {taskinfo_list[7]}")
        print(f"Notes : {taskinfo_list[8]}")

    def update_task(self,taskinfo_list,choice_number,information):
        taskinfo_list[choice_number] = information

    def complete_task(self,taskinfo_list):
        taskinfo_list[6] = date.today()
        taskinfo_list[4] = "Completed"


str_menu = "1. Create Task\n2. View All Tasks\n3. View Task\n4. Update Task\n5. Complete Task\n6. Delete Task\n7. Exit"
update_menu = "1.Update Title\n2.Update Description\n3.Update Priority\n4.Update Status\n5.Update Due Date\n6.Completion Date\n7.Update Tags\n8.Update Notes"
print(str_menu)
flag = True
while(flag == True):
    choice = int(input("Enter Choice:"))
    if (choice == 1):
        taskinfo = create_task()
    if (choice == 2):
        view_all_task()
    if (choice == 3):
        taskid_ask = input("Enter the TASK ID to view task:") 
        for i in range(len(task_list)):
            if (taskid_ask == task_list[i][0]):
                t1 = task(task_list[i])
                t1.view_task(task_list[i])
            else:
                print("Invalid TaskId")
    if (choice == 4):
        taskid_ask = input("Enter the TASK ID to update task:") 
        for i in range(len(task_list)):
            if (taskid_ask == task_list[i][0]):
                print(update_menu)
                choice_update = int(input("Enter Your Choice From Above:"))
                updated_info = input("Enter new info to update:")
                t2 = task(task_list[i])
                t2.update_task(task_list[i],choice_update,updated_info)
                t2.view_task(task_list[i])
            else:
                print("Invalid TaskId")
    if (choice == 5):
        taskid_ask = input("Enter the TASK ID to complete task:") 
        for i in range(len(task_list)):
            if (taskid_ask == task_list[i][0]):
                t3 = task(task_list[i])
                t3.complete_task(task_list[i])
                t3.view_task(task_list[i])
            else:
                print("Invalid TaskId")
    if (choice == 6):
        taskid_ask = input("Enter the TASK ID to delete task:")
        for i in range(len(task_list)):
            if (taskid_ask == task_list[i][0]):
                list_toremove = task_list[i]
                confirmation_ask = input("Enter 'yes' to permanently delete task:")
                if (confirmation_ask == "yes"):
                    task_list.remove(list_toremove)
                    print("Task Deleted Successfully !")
                else:
                    print("Task Deletion Aborted.")
            else:
                print("Invalid TaskId")
    if (choice == 7):
        flag = False
        break
    print("\n")
    print(str_menu)