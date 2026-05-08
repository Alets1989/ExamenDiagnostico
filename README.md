# Nombre del proyecto
Gestión de libros

# Descripcion
Aplicación para registrar, consultar, editar elementos existentes y eliminar elementos.
El proyecto esta orientado a fines academicos y muestra una implementacion funcional con interfaz basica.

# Tecnologias utilizadas
- Python 3
- Django
- HTML
- CSS
- JavaScript
- MySQL

# Funcionalidades
- Registrar nuevos libros.
- Consultar la lista de libros registrados.
- Editar libros existentes.
- Eliminar libros con confirmacion.

# Instrucciones para ejecutar el proyecto
1. Clonar o descargar el proyecto.
2. Abrir una terminal en la carpeta raiz del proyecto.
3. Instalar dependencias:
   - `pip install -r requirements.txt`
4. Verificar la configuracion de base de datos en `crud_django/settings.py` (MySQL).
5. Ejecutar migraciones:
   - `python manage.py migrate`
6. Iniciar el servidor:
   - `python manage.py runserver`
7. Abrir en el navegador:
   - http://127.0.0.1:8000

# Evidencias funcionamiento

[Pantalla principal](screenshots/PaginaPrincipal.png)
[Formulario registro](screenshots/RegistrarLibro.png)
[Consultar registros](screenshots/ConsultarRegistros.png)
[Editar registros](screenshots/EditarLibro.png)
[Eliminar registros](screenshots/EliminarLibro.png)


# Uso de IA
Se utilizo IA como apoyo en:
- `static/app.js`
- `static/styles.css`
