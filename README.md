# Compuintegral

Aplicación dedicada al sistema integral usando **Python 3.13.14**, **PySide6** y **SQLAlchemy**, incluye funciones de Usuario, control de Órdenes, etc.

# Requerimientos

- Python **3.13.14** (versión usada debido a `nautika`, es probable que funcione con versiones recientes)
- MySQL/MariaDB
- [uv](https://docs.astral.sh/uv/)

# Instalación

## Entorno de Desarrollo

Ejecuta los siguientes comandos para descargar el repositorio:

```zsh
git clone https://github.com/alnnu1/compuintegral.git
cd compuintegral
```

Después puedes crear el entorno virtual con el siguiente comando:

```zsh
uv sync
```

Puedes acceder a los paquetes directamente desde PATH usando el siguiente comando:

```zsh
source ./.venv/bin/activate
```

La aplicación utiliza las siguientes variables de entorno para acceder a la base de datos,
crea un archivo `.env` y reemplaza las credenciales correspondientes, los siguientes valores son los
valores por defecto de la aplicación:

```env
COMPUINTEGRAL_HOST=localhost
COMPUINTEGRAL_PORT=3306
COMPUINTEGRAL_USER=root
COMPUINTEGRAL_PASSWORD=root
COMPUINTEGRAL_SCHEMA=compuintegral
```

Puedes ejecutar la aplicación con el siguiente comando:

```zsh
uv run main.py
```

Esto creará un nuevo empleado privilegiado fijo en su primera ejecución y cuando no existan empleados privilegiados, 
con las siguientes credenciales:

- Usuario: **admin**
- Contraseña: **admin**

Es recomendable en producción **cambiar el nombre público, usuario y contraseña** una vez creado el empleado,
y mantener un solo usuario administrador en la base de datos si es posible.

Actualiza el `pyproject.toml` si se cambiaron/agregaron archivos, corre el archivo `generate_pyside_files.py`
y toma el resultado y colócalo dentro de `pyproject.toml`

Verifica el formato y reglas usando `ruff format` y `ruff check --fix`,

# Despliegue de la aplicación

Se necesita construir los objetos PySide6 para poder construir la aplicación, copia el resultado del script
`generate_pyside_files.py` y pégalos al archivo de `pyproject.toml`

Para hacer el despliegue necesitaremos la dependencia `patchelf` en caso de estar en linux,
ejecute el siguiente comando:

```zsh
uv sync --extra linux
```

Para despliegue en Windows se necesita `dumpbin`, tal como lo describe `pyside6-deploy`:
<https://doc.qt.io/qtforpython-6/deployment/deployment-pyside6-deploy.html#considerations>

Antes de hacer el despliegue se necesita construir el objeto para los objetos de PySide6 y crear la carpeta del ejecutable final
en la carpeta raíz:

```zsh
pyside6-project build .
mkdir build
```

Ejecute el siguiente comando para hacer el despliegue usando la configuración actual:

- Windows:

```zsh
pyside6-deploy -c pysidedeploy-windows.spec
```

- Linux:

```zsh
pyside6-deploy -c pysidedeploy-linux.spec
```

# Formato de código

https://peps.python.org/pep-0008

# Preferencias de nombre para SQL

https://www.sqlstyle.guide/

# Validación de modelos

Priorizar la validación general cuando esta afecte directamente a la integridad de los datos, 
en este caso directamente en SQLAlchemy; Para validación de syntax o que no realiza una carga al servidor 
(e.g. como longitud mínima, syntax de datos), realizar la validación usando `QValidator`

# TODO

- Reescribir todo en inglés, dejando UI en español
- Indicar indicaciones para tener el entorno compilar y construir y también para crear los ejecutables (.exe y .bin) en el README.
- Checar diferencia entre `selecinload` y `joined`
- Realizar un sistema de autenticación usando el mismo connection string o un servicio externo o alternativamente usuarios locales en la base de datos
- Realizar `docstring` para SQLAlchemy usando el parámetro de `doc=''`
- Generar docstring en general para clases y funciones
- Generar archivos `__init__.py` para poder importar modelos con un solo comando de importación
- Implementar `__repr__` en los modelos e imprimir estos de forma jerárquica.
- Checar el estado de `QAsyncio` para poder usarlo en lugar de `qasync`
- Ver como usar `typing` para anotar funciones
- Agregar archivo nativo de traducción de Qt para español, con el fin de tener una consistencia en los textos y permitir corregir errores gramaticales
- Considerar usar QML en algún momento
- Hacer la validación de fields
- Arreglar las tablas para que sea útil utilizarlas en el menú principal
