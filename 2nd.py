class task :
    def __init__(self, name, deadline):
        self.name = name
        self.deadline = deadline
class task_manager:
    def __init__(self):
        self .tasks = []
    def add_task(self, task):
        self.tasks.append(task)
    def remove_task(self, task):
        self.tasks.remove(task)
    def change_due_date(self, task, new_deadline):
        task.deadline = new_deadline
    def display_tasks(self):
        for task in self.tasks:
            print(f"Task: {task.name}, Deadline: {task.deadline}")
task1 = task("Finish report", "2024-07-01")
task2 = task("Prepare presentation", "2024-07-05")
manager = task_manager()
manager.add_task(task1)
manager.add_task(task2)
manager.display_tasks()
manager.change_due_date(task1, "2024-07-02")
manager.display_tasks()
manager.remove_task(task2)
manager.display_tasks()