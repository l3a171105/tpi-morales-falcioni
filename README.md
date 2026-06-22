# TPI Programación 1 - Morales y Falcioni
Sistema de gestion de paises
Descripción:
Este proyecto TPI consiste en una aplicación desarrollada en Python que permite gestionar información de países almacenada en un archivo CSV.
El sistema permite:

- Agregar países.
- Actualizar información existente.
- Buscar países por nombre.
- Filtrar países por continente.
- Filtrar países por rango de población.
- Filtrar países por rango de superficie.
- Ordenar países según distintos criterios.
- Obtener estadísticas generales.

Toda la información se almacena de forma persistente en el archivo paises.csv.

Requisitos:
Contar con Python instalado.

Ejecución:
Descargar o clonar el repositorio.
Verificar que los archivos main.py y paises.csv se encuentren en la misma carpeta.

Ejecutar:
Tpi_programacion1.py
Estructura del CSV

El archivo paises.csv contiene las siguientes columnas:

nombre	Nombre del país

poblacion	Cantidad de habitantes

superficie	Superficie en km²

continente	Continente al que pertenece


Ejemplo de uso

Entrada

1
Chile
19600000
756102
America

Salida

¡País agregado con éxito!

Funcionalidades

- Agregar país:

Permite registrar un nuevo país.

- Actualizar país:

Modifica la población y superficie de un país existente.

- Buscar país:

Busca coincidencias por nombre.

- Filtrar por continente:

Muestra los países pertenecientes a un continente específico.

- Filtrar por población:

Muestra países dentro de un rango de población.

- Filtrar por superficie:

Muestra países dentro de un rango de superficie.

- Ordenar países:

Ordena los registros por:

Nombre
Población
Superficie

En orden ascendente o descendente.

- Estadísticas:

Calcula:

País con mayor población.
País con menor población.
Promedio de población.
Promedio de superficie.
Cantidad de países por continente.

- Participación de los integrantes

Leandro Román Morales Vargas:
Desarrollo de la lógica de manejo de archivos CSV.

Mateo Falcioni Valenzuela:
Implementación de validaciones y manejo de errores.

Trabajo conjunto:
Diseño de las funcionalidades principales.
Desarrollo de filtros.
Implementación de estadísticas.
Desarrollo del menú principal.
Pruebas y corrección de errores.

Video demostrativo: https://www.youtube.com/watch?v=0pb7RKZ9tDI

Documentación PDF: https://drive.google.com/file/d/1amZn0vuLHztfSA_oRBLveANjZ-f_bfqZ/view?usp=sharing
