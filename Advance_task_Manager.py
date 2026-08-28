#ADVACE TASK MANAGER
import json

class Task():
    def __init__(self, id, title, description, priority, due_date, status, created_date):
        self.id = id
        self.title = title
        self.description = description
        self.priority = priority
        self.due_date = due_date
        self.status = status
        self.created_date = created_date


class TaskManager():
    def __init__(self):
        self.tasks = []

    def Addtask(self):
        id = int(input("Enter id: "))
        title = input("Enter the name of your task: ")
        description = input("Enter the description of your task: ")
        priority = input("Enter priority High,Medium or Low: ")
        due_date = input("Enter due date format dd/mm/yy: ")
        status = "incomplete"
        created_date = input("Enter todays date format dd/mm/yy :")

        Tmask = {
            "id": id,
            "title": title,
            "description": description,
            "priority": priority,
            "status": status,
            "due_date": due_date,
            "created_date": created_date
        }

        self.tasks.append(Tmask)

        with open("TaskData.json", "w") as file:
            json.dump(self.tasks, file, indent=4)

    def viewtask(self):
        task_id = int(input("Enter your task id: "))

        for task in self.tasks:
            if task["id"] == task_id:
                print(task)
                return

        print("Task not found")

    def taskedit(self):
        task_id = int(input("Enter your task id: "))

        ch = int(input('''What do you wish to change
                        1.Title
                        2.Description
                        3.Priority
                        4.Due date
                        5.Status   '''))

        for task in self.tasks:
            if task["id"] == task_id:

                if ch == 1:
                    New_title = input("Enter your new title: ")
                    task["title"] = New_title

                elif ch == 2:
                    New_description = input("Enter your new description: ")
                    task["description"] = New_description

                elif ch == 3:
                    New_priority = input("Enter your new priority: ")
                    task["priority"] = New_priority

                elif ch == 4:
                    New_due = input("Enter your new due date: ")
                    task["due_date"] = New_due

                elif ch == 5:
                    New_status = input("Enter your new status: ")
                    task["status"] = New_status

                else:
                    print("Incorrect input")
                    return

                with open("TaskData.json", "w") as file:
                    json.dump(self.tasks, file, indent=4)

                print("Task updated")
                return

        print("Task not found")

    def taskcomplete(self):
        task_id = int(input("Enter your task id: "))

        for task in self.tasks:
            if task["id"] == task_id:
                task["status"] = "Complete"

                with open("TaskData.json", "w") as file:
                    json.dump(self.tasks, file, indent=4)

                print("Task completed")
                return

        print("This task id doesn't exist")

    def taskdelete(self):
        task_id = int(input("Enter your task id: "))

        for task in self.tasks:
            if task["id"] == task_id:
                self.tasks.remove(task)

                print("Task deleted")

                with open("TaskData.json", "w") as file:
                    json.dump(self.tasks, file, indent=4)

                return

        print("Task not found")

    def tasksearching(self):
        keyword = input("Enter your keyword: ")

        found = False

        for task in self.tasks:
            if (keyword.lower() in task["title"].lower() or
                    keyword.lower() in task["description"].lower()):

                print("ID:", task["id"])
                print("Title:", task["title"])
                print("Status:", task["status"])
                print("Description:", task["description"])

                found = True

        if found == False:
            print("Not found")

    def taskfilter(self):
        km = int(input("Filter by 1.priority,2.status,3.duedate: "))

        if km == 1:
            kmp = input("Enter the priority you want to filter: ")

            found = False

            for task in self.tasks:
                if task["priority"].lower() == kmp.lower():

                    print("Id:", task["id"])
                    print("Title:", task["title"])
                    print("Status:", task["status"])
                    print("Description:", task["description"])

                    found = True

            if found == False:
                print("No such priority task exists")

        elif km == 2:
            kmp = input("Enter the status you want to filter: ")

            found = False

            for task in self.tasks:
                if task["status"].lower() == kmp.lower():

                    print("Id:", task["id"])
                    print("Title:", task["title"])
                    print("Status:", task["status"])
                    print("Description:", task["description"])

                    found = True

            if found == False:
                print("No such status task exists")

        elif km == 3:
            kmp = input("Enter the due date you want to filter: ")

            found = False

            for task in self.tasks:
                if task["due_date"] == kmp:

                    print("Id:", task["id"])
                    print("Title:", task["title"])
                    print("Status:", task["status"])
                    print("Description:", task["description"])

                    found = True

            if found == False:
                print("No task found for this due date")

        else:
            print("You wrote incorrectly")

    def tasksorting(self):
        com = int(input("How do you wish to sort 1.Id 2.Priority: "))

        if com == 1:
            sorted_tasks = sorted(self.tasks, key=lambda task: task["id"])
            print(sorted_tasks)

        elif com == 2:
            sorted_tasks = sorted(self.tasks, key=lambda task: task["priority"])
            print(sorted_tasks)

        else:
            print("incorrect input")

    def loadtasks(self):
        try:
            with open("TaskData.json", "r") as file:
                self.tasks = json.load(file)

        except FileNotFoundError:
            self.tasks = []


b = TaskManager()
b.loadtasks()

while True:

    kimono = int(input('''WELCOME TO TASK MANAGER
                        1.Add task
                        2.View task
                        3.Edit task
                        4.Complete task
                        5.Delete task
                        6.Seaerch from keyword
                        7.Filter
                        8.Sort
                        9.Exit
                        Enter your choice:
                    '''))

    if kimono == 1:
        b.Addtask()

    elif kimono == 2:
        b.viewtask()

    elif kimono == 3:
        b.taskedit()

    elif kimono == 4:
        b.taskcomplete()

    elif kimono == 5:
        b.taskdelete()

    elif kimono == 6:
        b.tasksearching()

    elif kimono == 7:
        b.taskfilter()

    elif kimono == 8:
        b.tasksorting()

    elif kimono == 9:
        print("Goodbye")
        break

    else:
        print("Wrong input")