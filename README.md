https://roadmap.sh/projects/task-tracker

# task-cli

A small command-line utility written in Python to manage a simple task list stored in a JSON file.

## Requirements
- Python 3.8 or higher.
- `pip` included with your Python installation.
- Unix-like environment (macOS/Linux) to run `task-cli.sh`; on Windows, you can use WSL or invoke the module directly with `python3 src/main.py`.

## Installation and Setup
1. Clone the repository and enter the project folder:
   ```sh
   git clone https://github.com/<your-username>/task-cli.git
   cd task-cli
   ```
2. (Optional) create a virtual environment to isolate dependencies:
   ```sh
   python3 -m venv .venv
   ```
3. Activate the virtual environment:
   - macOS / Linux:
     ```sh
     source .venv/bin/activate
     ```
   - Windows (PowerShell):
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
4. Update `pip` if desired. The project has no external dependencies, so no additional packages are required.

The application stores data in `tasks.json` at the root of the repository. The file is created automatically when any command is executed for the first time.

## CLI Usage
Make sure the script has execution permissions:
```sh
chmod +x task-cli.sh
```

Run commands with:
```sh
./task-cli.sh <command> [arguments]
```

You can also invoke the main module directly:
```sh
python3 src/main.py <command> [arguments]
```

### Available Commands
| Command            | Arguments                                 | Description                                                                 |
|--------------------|-------------------------------------------|------------------------------------------------------------------------------|
| `add`              | `<description>`                           | Creates a new task with `todo` status.                                       |
| `list`             | `[status]`                                | Lists tasks (all or filtered by `todo`, `in-progress`, `done`).              |
| `update`           | `<id> <new_description>`                  | Updates the description of the specified task.                               |
| `delete` / `del`   | `<id>`                                    | Deletes the specified task.                                                  |
| `mark-in-progress` | `<id>`                                    | Marks the task as **in progress**.                                           |
| `mark-done`        | `<id>`                                    | Marks the task as completed.                                                 |
| `help`             | —                                         | Displays a quick summary of supported commands.                              |

> Note: Tasks are identified by an incremental integer. To view the latest task ID, use `./task-cli.sh list`.

### Quick Example
```sh
./task-cli.sh add "Review pending items"
./task-cli.sh list
./task-cli.sh mark-in-progress 1
./task-cli.sh mark-done 1
./task-cli.sh delete 1
```

## Automated Testing
The project includes a set of unit tests based on `unittest`. Run the full test suite from the repository root with:
```sh
PYTHONPATH=src python3 -m unittest discover -s tests -p "test_*.py" -v
```

If you prefer not to prefix `PYTHONPATH` each time, you can export it once per session:
```sh
export PYTHONPATH=src
python3 -m unittest discover -s tests -p "test_*.py" -v
```

Tests that interact with the file system create a temporary `test_tasks.json` and delete it upon completion. If a test run is interrupted, you can remove it manually.
