#sample_taskinfo_list = ["task_id","title","description","priority","status","category","created_at","due date","completed date","tags","notes"]
from datetime import date
from datetime import datetime
task_list = []
status_samples = ['Upcoming', 'In Progress', 'Completed']
def create_task():

    task_id = task_list[-1][0] + 1 if task_list else 1
    title = input("Enter title:")
    description = input("Enter description:")
    while True:
        priority = input("Enter priority(Low/Medium/High/Critical):")
        if priority in ['Low', 'Medium', 'High', 'Critical']:
            break
    while True: 
        status = input("Enter status(Upcoming/In Progress/Completed):")
        if status in status_samples:
            break
    category = input("Enter Category:")
    created_at = datetime.now().isoformat()
    due_date_raw = input("Enter due date format(YYYY-MM-DD):")
    due_date = datetime.strptime(due_date_raw, "%Y-%m-%d").date()
    if (status == status_samples[0] or status == status_samples[1]):
        completed_date = None
    else:
        completed_date_raw = input("Enter Completion date format(YYYY-MM-DD):")
        completed_date = datetime.strptime(completed_date_raw, "%Y-%m-%d").date()
    tags = input("Enter tags:")
    notes = input("Enter notes:")
    print("\n")
    task_infolist = [task_id,title,description,priority,status,category,created_at,due_date,completed_date,tags,notes]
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
        self.category = taskinfo_list[5]
        self.created_at = taskinfo_list[6]
        self.due_date = taskinfo_list[7]
        self.complete_date = taskinfo_list[8]
        self.tags = taskinfo_list[9]
        self.notes = taskinfo_list[10]

    def view_task(self):
        print(f"Task ID : {self.taskid}")
        print(f"Title : {self.title}")
        print(f"Description : {self.description}")
        print(f"Priority : {self.priority}")
        print(f"Status : {self.status}")
        print(f"Category : {self.category}")
        print(f"Created At : {self.created_at}")
        print(f"Due Date : {self.due_date}")
        print(f"Completion Date : {self.complete_date}")
        print(f"Tags : {self.tags}")
        print(f"Notes : {self.notes}")

    def update_task(self,taskinfo_list,choice_number,information):
        taskinfo_list[choice_number] = information

    def complete_task(self):
        self.complete_date = date.today()
        self.status = "Completed"


str_menu = "1. Create Task\n2. View All Tasks\n3. View Task\n4. Update Task\n5. Complete Task\n6. Delete Task\n7. Exit"
update_menu = "1.Update Title\n2.Update Description\n3.Update Priority\n4.Update Status\n5.Update Category\n6.Created date\n7.Update Due Date\n8.Update Completion Date\n9.Update Tags\n10.Update Notes"
print(str_menu)
flag = True
while(flag == True):
    try:
        choice = int(input("Enter Choice:"))
    except ValueError:
        print("Please enter a number.")
        continue

    if (choice == 1):
        taskinfo = create_task()

    if (choice == 2):
        view_all_task()

    if (choice == 3):
        taskid_ask = int(input("Enter the TASK ID to view task:")) 
        for i in range(len(task_list)):
            if (taskid_ask == task_list[i][0]):
                t1 = task(task_list[i])
                t1.view_task()
                break
        else:
            print("Invalid TaskId")

    if (choice == 4):
        taskid_ask = int(input("Enter the TASK ID to update task:"))
        for i in range(len(task_list)):
            if (taskid_ask == task_list[i][0]):
                print(update_menu)
                choice_update = int(input("Enter Your Choice From Above:"))
                if (choice_update in [6,7,8]):
                    updated_info_raw = input("Enter Date in format YYYY-MM-DD:")
                    updated_info = datetime.strptime(updated_info_raw,"%Y-%M-%D").date()
                    t2 = task(task_list[i])
                    t2.update_task(task_list[i],choice_update,updated_info)
                    t2.view_task()
                else:
                    updated_info = input("Enter new info to update:")
                    t2 = task(task_list[i])
                    t2.update_task(task_list[i],choice_update,updated_info)
                    t2.view_task()
                break
        else:
            print("Invalid TaskId")
           
    if (choice == 5):
        taskid_ask = int(input("Enter the TASK ID to update task:")) 
        for i in range(len(task_list)):
            if (taskid_ask == task_list[i][0]):
                t3 = task(task_list[i])
                t3.complete_task()
                t3.view_task()
                break
        else:
            print("Invalid Task ID")

    if (choice == 6):
        taskid_ask = int(input("Enter the TASK ID to update task:"))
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