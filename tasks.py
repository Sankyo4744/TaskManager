class Task:
    ALLOWED_PRIORITYS = frozenset({"HIGH", "MEDIUM", "LOW"})

    def __init__(self, id:int, title:str, description:str, priority:str):

        prioritys_norm = priority.upper()
        if prioritys_norm not in self.ALLOWED_PRIORITYS:
            raise ValueError(f"Valor no soportado: {priority}")
        
        self.id = id
        self.title = title
        self.description = description
        self.priority = priority.upper()
        self.completed = False
    
    def complete(self):
        self.completed = True
    
    def change_priority(self, new_priority):
        new_priority_n = new_priority

        if new_priority_n.upper() not in self.ALLOWED_PRIORITYS:
            print("Tipo de prioridad no valida")
            raise ValueError("Ingrese una entrada valida")
        else:
            self.priority = new_priority_n.upper()
        return self.priority

    def show_info(self):
        print(f"Esta es la informacion que tiene la tarea. ID: {self.id}, Titulo: {self.title}, Descripcion: {self.description}, Prioridad: {self.priority}, Completada: {self.completed}")

    def update_description(self, new_description):
        new_description = new_description.strip(" ")
        if len(new_description) <= 0:
<<<<<<< HEAD
            raise ValueError("Task description must not be blank")
=======
            raise ValueError("Invalid task description")
>>>>>>> feature/improve-validation
        else:
            self.description = new_description

class TaskManager:
    def __init__(self):
        self.task = []

    def add_task(self, task:Task):
        if len(self.task) == 0:
            self.task.append(task)
            print(f"Tarea agregada: {task.title}")
        else:
            if self.find_task(task.id) in self.task:
                raise ValueError("La tarea ya existe")
            else:
                self.task.append(task)
                print("Tarea agregada con existo")

    def remove_task(self, id_remove:int):
        found_task = self.find_task(id_remove)
        self.task.remove(found_task)

    def find_task(self, id_find:int):
        for i in self.task:
            if i.id == id_find:
                return i

    def show_tasks(self):
        for i in self.task:
            print(f"{i.id}, {i.title}, {i.description}, {i.priority}, {i.completed}")

    def show_completed_tasks(self):
        for i in self.task:
            if i.completed == True:
                print(f"Tarea completada: {i.title}, Descripcion: {i.description}, Prioridad: {i.priority}")
