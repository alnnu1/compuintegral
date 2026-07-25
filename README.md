# Compu-Fácil

# Formato de código

https://peps.python.org/pep-0008

# Preferencias de nombre para SQL

https://www.sqlstyle.guide/

# Validación de modelos

Priorizar la validación general cuando esta afecte directamente a la integridad de los datos, 
en este caso directamente en SQLAlchemy; Para validación de syntax o que no realiza una carga al servidor 
(e.g. como longitud mínima, syntax de datos), realizar la validación usando `QValidator`

# TODO

- Indicar indicaciones para tener el entorno compilar y construir y también para crear los ejecutables (.exe y .bin) en el README.
- Realizar un sistema de autenticación usando el mismo connection string o un servicio externo o alternativamente usuarios locales en la base de datos
- Realizar `docstring` para SQLAlchemy usando el parámetro de `doc=''`
- Generar docstring en general para clases y funciones
- Generar archivos `__init__.py` para poder importar modelos con un solo comando de importación
- Buscar una forma para establecer `nullable=False` para todas las columnas en SQLAlchemy
- Implementar `__repr__` en los modelos e imprimir estos de forma jerárquica.
- Checar el estado de `QAsyncio` para poder usarlo en lugar de `qasync`
- Ver como usar `typing` para anotar funciones
- Agregar archivo nativo de traducción de Qt para español, con el fin de tener una consistencia en los textos y permitir corregir errores gramaticales
- Considerar usar QML en algún momento
- Checar el nombramiento de variables, comentarios, etc. para decidir entre español o inglés.
- Hacer la validación de fields
- Arreglar las tablas para que sea útil utilizarlas en el menú principal
