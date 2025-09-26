# task-cli

Pequeña utilidad de línea de comandos escrita en Python para gestionar un listado de tareas sencillo almacenado en un archivo JSON.

## Requisitos
- Python 3.8 o superior.
- `pip` incluido con tu instalación de Python.
- Entorno tipo Unix (macOS/Linux) para ejecutar `task-cli.sh`; en Windows puedes usar WSL o invocar el módulo directamente con `python3 src/main.py`.

## Instalación y configuración
1. Clona el repositorio y entra en la carpeta del proyecto:
   ```sh
   git clone https://github.com/<tu-usuario>/task-cli.git
   cd task-cli
   ```
2. (Opcional) crea un entorno virtual para aislar las dependencias:
   ```sh
   python3 -m venv .venv
   ```
3. Activa el entorno virtual:
   - macOS / Linux:
     ```sh
     source .venv/bin/activate
     ```
   - Windows (PowerShell):
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
4. Actualiza `pip` si lo deseas. El proyecto no requiere dependencias externas, por lo que no hay paquetes adicionales que instalar.

La aplicación persiste la información en `tasks.json` en la raíz del repositorio. El archivo se crea automáticamente al ejecutar cualquier comando por primera vez.

## Uso del CLI
Asegúrate de que el script tenga permisos de ejecución:
```sh
chmod +x task-cli.sh
```

Ejecuta comandos con:
```sh
./task-cli.sh <comando> [argumentos]
```

También puedes invocar el módulo principal directamente:
```sh
python3 src/main.py <comando> [argumentos]
```

### Comandos disponibles
| Comando            | Argumentos                                | Descripción                                                                 |
|--------------------|-------------------------------------------|------------------------------------------------------------------------------|
| `add`              | `<descripcion>`                           | Crea una nueva tarea en estado `todo`.                                       |
| `list`             | `[status]`                                | Lista tareas (todas o filtradas por `todo`, `in-progress`, `done`).          |
| `update`           | `<id> <nueva_descripcion>`                | Actualiza la descripción de la tarea indicada.                               |
| `delete` / `del`   | `<id>`                                    | Elimina la tarea correspondiente.                                            |
| `mark-in-progress` | `<id>`                                    | Marca la tarea como **en progreso**.                                         |
| `mark-done`        | `<id>`                                    | Marca la tarea como completada.                                              |
| `help`             | —                                         | Muestra un resumen rápido de los comandos soportados.                        |

> Nota: Las tareas se identifican con un entero incremental. Para ver el identificador más reciente puedes usar `./task-cli.sh list`.

### Ejemplo rápido
```sh
./task-cli.sh add "Revisar pendientes"
./task-cli.sh list
./task-cli.sh mark-in-progress 1
./task-cli.sh mark-done 1
./task-cli.sh delete 1
```

## Pruebas automatizadas
El proyecto incluye un conjunto de pruebas unitarias basado en `unittest`. Ejecuta la batería completa desde la raíz del repositorio con:
```sh
PYTHONPATH=src python3 -m unittest discover -s tests -p "test_*.py" -v
```

Si prefieres no anteponer `PYTHONPATH` en cada ejecución, puedes exportarlo una vez por sesión:
```sh
export PYTHONPATH=src
python3 -m unittest discover -s tests -p "test_*.py" -v
```

Las pruebas que interactúan con el archivo crean un `test_tasks.json` temporal y lo eliminan al terminar. Si una ejecución se interrumpe, puedes borrarlo manualmente.
