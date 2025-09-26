#!/usr/bin/env python3

import argparse
from service.task_service import TaskService

def main():
    parser = argparse.ArgumentParser(prog="task-cli", description="Gestor de tareas desde la terminal")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Comando: add
    add_parser = subparsers.add_parser("add", help="Agregar una nueva tarea")
    add_parser.add_argument("description", type=str, help="Descripción de la tarea")

    # Comando: list
    list_parser = subparsers.add_parser("list", help="Listar todas las tareas")

    # Comando: delete
    delete_parser = subparsers.add_parser("delete", help="Eliminar una tarea por ID")
    delete_parser.add_argument("id", type=int, help="ID de la tarea a eliminar")

    args = parser.parse_args()
    service = TaskService()

    if args.command == "add":
        task = service.add_task(args.description)
         print(f"Task added successfully (ID: {task.id})")

    elif args.command == "list":
        tasks = service.list_tasks()
        if not tasks:
            print("No hay tareas registradas.")
        else:
            for t in tasks:
                print(f"[{t.id}] {t.description} - {t.status}")

    elif args.command == "delete":
        success = service.delete_task(args.id)
        if success:
            print(f"Tarea eliminada ✅: ID {args.id}")
        else:
            print(f"{args.id} no corresponde a ninguna tarea existente.")

if __name__ == "__main__":
    main()
