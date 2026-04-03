from fastapi import FastAPI, HTTPException
from typing import List

app = FastAPI()

# Lista de tareas simulada
tasks = [
    {"id": 1, "description": "Hacer la compra", "completed": False},
    {"id": 2, "description": "Pagar las facturas", "completed": False},
]

# Endpoint para obtener todas las tareas
@app.get("/tasks/")
def read_tasks():
    return tasks

# Endpoint para obtener una tarea por su ID
@app.get("/tasks/{task_id}")
def read_task(task_id: int):
    if task_id < 1 or task_id > len(tasks):
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    
    return tasks[task_id - 1]


# Endpoint para crear una nueva tarea
@app.post("/tasks/")
def create_task(description: str):
    new_task = {"id": len(tasks) + 1, "description": description, "completed": False}
    tasks.append(new_task)
    return new_task

# Endpoint para marcar una tarea como completada
@app.put("/tasks/{task_id}")
def update_task(task_id: int, completed: bool):
    if task_id < 1 or task_id > len(tasks):
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    
    tasks[task_id - 1]["completed"] = completed
    return tasks[task_id - 1]

# Endpoint para eliminar una tarea
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id < 1 or task_id > len(tasks):
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    
    return tasks.pop(task_id - 1)