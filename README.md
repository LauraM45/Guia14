# Gestor de Libros (ORM)
# Instrucciones de uso 
1. Activar el entorno virtual:
   ~~~
   venv\Scripts\activate  (Windows)
   source venv/bin/activate  (Linux / macOS)
   ~~~

2. Instalar dependencias:
   ~~~
   pip install SQLAlchemy
   ~~~

3. Ejecutar el menú principal del sistema:
   ~~~
   python -m vista.main
   ~~~

4. Ejecutar la demostración de concurrencia:
   ~~~
   python concurrencia_demo.py
   ~~~

La base de datos se crea automáticamente en la carpeta `datos/libros.db`.

Autor: Laura Sofia Moreno Suarez, 20242020160.


Proyecto para la Guía 14. Incluye dos entidades (Categoria, Libro) con relación 1-N,
CRUD, transacciones y demostración de concurrencia con threads.
