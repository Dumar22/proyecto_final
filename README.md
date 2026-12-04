# Proyecto Final Boletería de Cine

**Asignatura:** Fundamentos de Programación  
**Lenguaje:** Python 3

## Descripción

Este proyecto consiste en un sistema de boletería de cine que permite gestionar la compra de entradas, controlar los puestos disponibles y calcular el recaudo de cada función mediante un menú interactivo en consola.

## Funciones de cine

| Función | Precio por entrada | Puestos |
| --- | ---: | ---: |
| Aventura | $16.000 COP | 12 |
| Comedia | $14.000 COP | 12 |
| Misterio | $18.000 COP | 12 |

## Funcionalidades

- Mostrar funciones, precios y puestos disponibles.
- Registrar compras con nombre del cliente, función, cantidad, puestos y cargo adicional por entrada.
- Aplicar un descuento del 15 % en compras de cuatro o más entradas.
- Consultar compras y buscar por nombre del cliente.
- Modificar el nombre del cliente, mostrando el antes y el después.
- Cancelar compras completas y liberar los puestos correspondientes.
- Consultar el resumen de entradas vigentes, puestos libres y recaudo por función.
- Validar los datos ingresados y evitar la duplicación de puestos en una misma función.

## Conceptos aplicados

- Variables, constantes y tipos de datos.
- Operadores aritméticos, lógicos y relacionales.
- Condicionales `if`, `elif` y `else`.
- Ciclos `for` y `while`.
- Listas y diccionarios.
- Funciones, parámetros y valores de retorno.
- Manejo de excepciones con `try` y `except`.
- Entrada y salida de datos mediante `input()` y `print()`.

## Ejecución

Se requiere Python 3. No es necesario instalar librerías externas.

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto en una terminal.
3. Ejecutar:

```bash
python boleteria.py
```

## Menú principal

1. Mostrar funciones y puestos.
2. Registrar compra.
3. Consultar compras.
4. Buscar compra por cliente.
5. Modificar nombre del cliente.
6. Cancelar compra.
7. Resumen por función.
8. Salir.

## Consideraciones

Los datos se almacenan en memoria durante la ejecución del programa. El descuento se calcula sobre el subtotal, incluyendo los cargos adicionales. Las compras canceladas no se incluyen en el recaudo vigente.

## Agradecimientos

Un agradecimiento especial a **Sebastián Guerrero** por su apoyo durante el desarrollo de este proyecto académico.

---
Proyecto académico desarrollado para aplicar los conocimientos adquiridos en Fundamentos de Programación.
