# NovaChiwis

Sistema de gestión de tienda desarrollado con **FastAPI, SQLAlchemy y SQLite**. Permite administrar productos, categorías, proveedores, clientes y ventas mediante una API REST y una interfaz web.

## Objetivo

Desarrollar un sistema backend que facilite la administración de una tienda, permita realizar operaciones CRUD y mantenga la integridad de la información mediante relaciones entre tablas.

## Tecnologías utilizadas

- Python
- FastAPI
- SQLAlchemy
- SQLite
- HTML
- CSS
- JavaScript
- Uvicorn

## Módulos del sistema

El sistema cuenta con los siguientes módulos:

1. **Productos:** registrar, consultar, modificar y eliminar productos.
2. **Categorías:** administrar las categorías de los productos.
3. **Proveedores:** gestionar la información de los proveedores.
4. **Clientes:** registrar y administrar clientes.
5. **Ventas:** registrar, consultar, modificar y eliminar ventas, así como controlar las existencias.

Cada módulo cuenta con operaciones CRUD mediante endpoints de FastAPI.

## Base de datos

Se utiliza SQLite como sistema de gestión de base de datos. La estructura incluye seis tablas relacionadas:

- categorias
- proveedores
- clientes
- productos
- ventas
- detalles_venta

Se implementaron claves primarias, claves foráneas y reglas de integridad referencial.

## Ejecución local

1. Clonar el repositorio:

   `git clone https://github.com/daliaA124/NovaChiwis.git`

2. Entrar a la carpeta:

   `cd NovaChiwis`

3. Crear un entorno virtual:

   `python -m venv .venv`

4. Activar el entorno virtual en Windows:

   `.venv\Scripts\activate`

5. Instalar las dependencias:

   `pip install -r requirements.txt`

6. Iniciar el servidor:

   `uvicorn main:app --reload`

7. Abrir la aplicación:

   `http://127.0.0.1:8000`

## Documentación de la API

FastAPI proporciona documentación interactiva mediante Swagger:

`http://127.0.0.1:8000/docs`

## Despliegue

- Aplicación web: https://novachiwis.onrender.com/
- Documentación API: https://novachiwis.onrender.com/docs
- Repositorio GitHub: https://github.com/daliaA124/NovaChiwis

## Consideraciones

La versión publicada utiliza SQLite. En el servicio gratuito de alojamiento, los datos pueden perderse al reiniciar o volver a desplegar la aplicación, por lo que no debe utilizarse para almacenar información real o sensible.

## Autor

Proyecto académico desarrollado como práctica de backend con FastAPI.