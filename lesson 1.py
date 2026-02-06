#
# class Monitor:
#     def __init__(self):
#         pass
#
#     def on(self):
#         return "Монитор включен"
#
# class Keyboard:
#     def __init__(self):
#         pass
#
#     def type(self):
#          return "клавиатура печатает"
# class Mouse:
#     def __init__(self):
#         pass
#
#     def click(self):
#         return "мышь кликает"
#
# class Computer:
#     def __init__(self,brand):
#         self.brand=brand
#         self.Monitor=Monitor()
#         self.Keyboard=Keyboard()
#         self.Mouse=Mouse()
#
#     def start(self):
#         return f'{self.brand}:компьютер включен'
#
# pc=Computer('Lenovo')
# print(pc.start())
# print(pc.Monitor.on())
# print(pc.Keyboard.type())
# print(pc.Mouse.click())



#
#
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def speak(self):
#         print(self.name, self.age)
#
# p=Person("John", 36)
# p2=P



# class Task:
#     def __init__(self, title, priority="обычный"):
#         self.title = title
#         self.priority = priority
#         self.completed = False
#
#     def complete(self):
#         self.completed = True
#
#     def __str__(self):
#         status = "✔" if self.completed else "✘"
#         return f"[{status}] {self.title} ({self.priority})"
# class ImportantTask(Task):
#     def __init__(self, title, deadline):
#         super().__init__(title, priority="важный")
#         self.deadline = deadline
#
#     def __str__(self):
#         return super().__str__() + f" | дедлайн: {self.deadline}"
# class TaskManager:
#     def __init__(self):
#         self._tasks = []
#
#     def add_task(self, task):
#         self._tasks.append(task)
#
#     def show_tasks(self):
#         if not self._tasks:
#             print("Задач нет")
#         for i, task in enumerate(self._tasks, 1):
#             print(f"{i}. {task}")
#
#     def complete_task(self, index):
#         try:
#             self._tasks[index].complete()
#         except IndexError:
#             print("Неверный номер задачи")
# class Storage:
#     FILE = "tasks.txt"
#
#     @staticmethod
#     def save(tasks):
#         with open(Storage.FILE, "w", encoding="utf-8") as f:
#             for task in tasks:
#                 f.write(str(task) + "\n")
# manager = TaskManager()
#
# while True:
#     print("\n1 — Добавить задачу")
#     print("2 — Показать задачи")
#     print("3 — Завершить задачу")
#     print("0 — Выход")
#
#     choice = input("Выбор: ")
#
#     if choice == "1":
#         title = input("Название: ")
#         manager.add_task(Task(title))
#     elif choice == "2":
#         manager.show_tasks()
#     elif choice == "3":
#         num = int(input("Номер задачи: ")) - 1
#         manager.complete_task(num)
#     elif choice == "0":
#         Storage.save(manager._tasks)
#         break
