# Formato de codigo

https://peps.python.org/pep-0008

# Preferencias de nombre para SQL

https://www.sqlstyle.guide/

# Validación de modelos

Priorizar la validación general cuando esta afecte directamente a la integridad de los datos, 
en este caso directamente en sqlalchemy; Para validación de syntax o que no realize una carga al servidor 
(e.g. como longitud minima, syntax de datos), realizar la validación usando `QValidator`

# TODO

- Realizar un sistema de de autenticación usando el mismo connection string o un servicio externo
- Realizar docstring para sqlalchemy usando el parametro de `doc=''`
- Docstring en general para clases y funciones
- Buscar una forma para establacer `nullable=False` para todas las columnas en sqlalchemy
- Checar el estado de `QAsyncio` para poder usarlo en lugar de `qasync`

# Modelos

## Clientes

Indica los valores necesarios para agregar clientes siendo su nombre y telefono, el telefono esta formateado
como '### ### ####' por ahora.
