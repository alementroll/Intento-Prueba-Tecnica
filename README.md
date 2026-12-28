# Catalogo de productos 

API REST en Django y Django REST Framework para administrar un catalogo de productos.

## Instrucciones de ejecucion

1. Clonar el repositorio y entrar a la carpeta:

```powershell
git clone https://github.com/alementroll/Intento-Prueba-Tecnica.git
cd Intento-Prueba-Tecnica
```

2. Crear y activar el entorno virtual (Windows, PowerShell):

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

En macOS o Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Instalar las librerias necesarias 

```powershell
pip install -r requirements.txt
```

4. Entrar en la carpeta de manage.py

```powershell
cd .\ProjectoTecnico\
```

5. crear la base de datos

```powershell
py manage.py migrate
```

6. Arrancar el servidor

```powershell
py manage.py runserver
```

La api queda disponible en http://127.0.0.1:8000/api/, para detenerlo ocupar Ctrl+C

7. Ejecutar las pruebas

```powershell
py manage.py test
```

## Decisiones y observaciones

1. Se ocupo en el modelo de productos en la columna de categorias la opcion de eliminacion Protect, porque esta bloquea la eliminacion de cualquier categoria si tiene algun producto enlazado a el, y se ocupo para mostrar el error de eliminar una categoria con productos dentro el error 409 en vez del 400, porque este error no fue producto de un error del cliente, sino que su solicitud choca con las reglas del sistema.

2. Se uso `request.query_params` en `get_queryset` para filtrar los productos por categoría en vez de una libreria como `django-filter` porque el enunciado pedia soluciones simples, y agregar una libreria complicaria mas la configuracion que tendria que hacer el usuario para hacer funcionar el proyecto.

3. Antes al ingresar en la url una categoría con letras daba un error 500, ahora se controlo y definio ese error para que diera un error 400 al validar que el valor sea solo digitos antes de filtrar el producto, avisando al usuario del ingreso de un valor invalido para la categoria.

4. Una mejora pendiente es el listado que devuelve todo de una vez, al escalar el proyecto la respuesta de cada listado seria enorme, a futuro se podria implementar la paginacion.

5. Tambien se podrian generar mas pruebas, actualmente se cuenta con dos y no alcanzan a cubrir el filtro, o la búsqueda ni el borrado protegido, asi que a futuro se podrian crear mas pruebas para asegurar el funcionamiento correcto del proyecto.

6. El SECRET_KEY se lee en la variable `DJANGO_SECRET_KEY`, si no existe se usa la clave de desarrrollo para que el proyecto funcione sin configuracion extra

## Herramientas de IA utilizadas

Ocupe La IA Claude con una skill llamada coding tutor, explicandome conceptos, pasos a seguir, buenas practicas y cosas necesarias para que un proyecto funcione, sin escribir la solucion por mi y ocupando codigo para explicarme el funcionamiento y el uso de cada parte.