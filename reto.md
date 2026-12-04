https://roadmap.sh/projects/expense-tracker

# Seguimiento de Gastos (Expense Tracker)
Construye una aplicación simple de seguimiento de gastos para administrar tus finanzas.

Construye una aplicación simple de seguimiento de gastos para administrar tus finanzas. La aplicación debe permitir a los usuarios agregar, eliminar y ver sus gastos. La aplicación también debe proporcionar un resumen de los gastos.

## Requisitos
La aplicación debe ejecutarse desde la línea de comandos y debe tener las siguientes características:

* Los usuarios pueden agregar un gasto con una descripción y un monto. ✔
* Los usuarios pueden actualizar un gasto. ✔
* Los usuarios pueden eliminar un gasto. ✔
* Los usuarios pueden ver todos los gastos. ✔
* Los usuarios pueden ver un resumen de todos los gastos. ✔
* Los usuarios pueden ver un resumen de los gastos de un mes específico (del año actual). ✔

Aquí hay algunas características adicionales que puedes agregar a la aplicación:

* Agregar categorías de gastos y permitir a los usuarios filtrar los gastos por categoría. ✔
* Permitir a los usuarios establecer un presupuesto para cada mes y mostrar una advertencia cuando el usuario supere el presupuesto. ✔
* Permitir a los usuarios exportar los gastos a un archivo CSV.

* Usar argument_group

La lista de comandos y su salida esperada se muestra a continuación:

```bash
\$ expense-tracker add --description "Lunch" --amount 20
# Gasto agregado con éxito (ID: 1)

\$ expense-tracker add --description "Dinner" --amount 10
# Gasto agregado con éxito (ID: 2)

\$ expense-tracker list
# ID  Date       Description  Amount
# 1   2024-08-06  Lunch        \$20
# 2   2024-08-06  Dinner       \$10

\$ expense-tracker summary
# Total expenses: \$30

\$ expense-tracker delete --id 2
# Gasto eliminado con éxito

\$ expense-tracker summary
# Total expenses: \$20

\$ expense-tracker summary --month 8
# Total expenses for August: \$20
```

## Implementación
Puedes implementar la aplicación utilizando cualquier lenguaje de programación de tu elección. Aquí hay algunas sugerencias:

* Utiliza cualquier lenguaje de programación y cualquier módulo disponible para analizar argumentos de comando (por ejemplo, Python con `argparse`, Node.js con `commander`, etc.).
* Utiliza un archivo de texto simple para almacenar los datos de los gastos. Puedes usar JSON, CSV o cualquier otro formato para almacenar los datos.
* Agrega manejo de errores para gestionar entradas inválidas y casos extremos (por ejemplo, montos negativos, IDs de gastos inexistentes, etc.).
* Utiliza funciones para modularizar el código y hacer que sea más fácil de probar y mantener.

La idea de este proyecto es una excelente manera de practicar tus habilidades de construcción de lógica y aprender cómo interactuar con el sistema de archivos utilizando una aplicación CLI. También te ayudará a comprender cómo administrar datos y proporcionar información útil a los usuarios de manera estructurada.
