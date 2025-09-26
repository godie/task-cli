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
    list_parser.add_argument("status", type=str, nargs="?", choices=["todo", "in-progress", "done"], help="estatus de las tareas")

    # Comando: delete
    delete_parser = subparsers.add_parser("delete", help="Eliminar una tarea por ID")
    delete_parser.add_argument("id", type=int, help="ID de la tarea a eliminar")

    # Comando: update
    update_parser = subparsers.add_parser("update", help="Actualizar una tarea por ID")
    update_parser.add_argument("id", type=int, help="ID de la tarea a Actualizar")
    update_parser.add_argument("description", type=str, help="description de la tarea a Actualizar")

    # Command mark-in-progress
    progress_parser = subparsers.add_parser("mark-in-progress", help="mark in progress ID")
    progress_parser.add_argument("id", type=int, help="ID de la tarea a progresar")

    # Command mark-done
    mark_done_parser = subparsers.add_parser("mark-done", help="mark-done una tarea por ID")
    mark_done_parser.add_argument("id", type=int, help="ID de la tarea a mark-done")

    args = parser.parse_args()
    service = TaskService()

    if args.command == "add":
        task = service.add_task(args.description)
        print(f"Task added successfully (ID: {task.id})")

    elif args.command == "list":
        tasks = service.list_tasks(args.status)
        if not tasks:
            print("No hay tareas registradas.")
        else:
            print(f" ID |  DESCRIPTION | STATUS. ")
            for t in tasks:
                print(f"[{t.id}] | {t.description} | {t.status}")

    elif args.command == "delete":
        success = service.delete_task(args.id)
        if success:
            print(f"Tarea eliminada: ID {args.id}")
        else:
            print(f"{args.id} no corresponde a ninguna tarea existente.")
    
    elif args.command == "update":
        success = service.update_description(args.id, args.description)
        if success:
            print(f"Tarea actualizada: ID {args.id}")
        else:
            print(f"{args.id} no corresponde a ninguna tarea existente.")
    
    elif args.command == "mark-in-progress" or args.command == "mark-done":
        status = 'progress'
        if args.command == "mark-done":
            status = 'done'
        
        success = service.update_status(args.id, status)
        if success:
            print(f"Tarea Done: ID {args.id}")
        else:
            print(f"{args.id} no corresponde a ninguna tarea existente.")

if __name__ == "__main__":
    main()
