#!/bin/sh

if [ -z "$1" ]; then
    echo "{ERROR} Command not present"
    exit 1
fi

command=$1
shift

valid=false
for cmd in add update delete del mark-in-progress mark-done list help; do
    if [ "$cmd" = "$command" ]; then
        valid=true
        break
    fi
done

if [ "$valid" = true ]; then
    case $command in
        add)
            python3 src/main.py add "$@"
            ;;
        update)
            echo "Update Task"
            python3 src/main.py update "$@"
            ;;
        delete | del)
            echo "Delete Task"
            python3 src/main.py delete "$@"
            ;;
        mark-in-progress)
            echo "Mark-in-progress Task"
            python3 src/main.py mark-in-progress "$@"
            ;;
        mark-done)
            echo "Mark-Done Task"
            python3 src/main.py mark-done "$@"
            ;;
        list)
            echo "Lists Tasks"
            python3 src/main.py list "$@"
            ;;
        help)
            echo "Help task-cli"
            echo "Available commands: add, update, delete, mark-in-progress, list, help"
            ;;
    esac
else
    echo "{ERROR} Command '$command' is not a valid command"
    exit 1
fi
