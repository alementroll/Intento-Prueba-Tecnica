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