Markdown
# 🏥 Sistema de Laboratorio Clínico

Este es un sistema de gestión para laboratorios clínicos desarrollado con **Django**. Permite administrar el registro de pacientes, gestión de exámenes y resultados de laboratorio.

## 🛠️ Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:
*   **Python 3.12+**
*   **Git**
*   Acceso al repositorio en **Redmine** mediante la red (Tailscale/VPN).

## 🚀 Configuración Inicial para Desarrolladores

Sigue estos pasos para configurar el entorno de desarrollo en tu máquina local:

### 1. Clonar el repositorio
Bash
```
git clone <URL_DE_TU_REPOS_EN_REDMINE>
cd proyecto-hdp
```
### 2. Crear y activar el entorno virtual
Es fundamental usar un entorno virtual para mantener las dependencias aisladas.


Bash
```
python -m venv venv
.\venv\Scripts\activate
  ```  
### 3. Instalar dependencias
Con el entorno activo, instala Django y las librerías necesarias:

Bash
```
pip install -r requirements.txt
```
### 4. Configurar la Base de Datos
Aplica las migraciones para crear las tablas en tu base de datos local (SQLite):

Bash
```
python manage.py migrate
```

### 5. Crear acceso al Panel de Administración (Opcional)
Crea tu propio usuario administrador para gestionar los datos:

Bash
```
python manage.py createsuperuser
```
### 6. Iniciar el servidor
Bash
```
python manage.py runserver
```

Ahora puedes acceder al sistema en http://127.0.0.1:8000 y al panel administrativo en http://127.0.0.1:8000/admin.

## 📂 Estructura del Proyecto
proyecto_laboratorio/

├── .gitignore             <-- Para ignorar venv y db.sqlite3

├── requirements.txt

├── manage.py

├── configuracion/         <-- El "Cerebro"

├── laboratorio/           <-- La lógica (Pacientes, Médicos, Citas)

├── static/                <-- CSS, JS, Logos

├── templates/             <-- Tus archivos HTML

└── media/                 <-- PDF de resultados (Ignorado en Git)

## 🤝 Reglas de Colaboración
Nuevas librerías: Si instalas algo nuevo con pip, recuerda actualizar el archivo de requisitos:
pip freeze > requirements.txt.

Modelos: Si realizas cambios en models.py, siempre ejecuta:
python manage.py makemigrations y sube los archivos generados en la carpeta migrations/.

Git: No subir carpetas venv/, __pycache__ ni el archivo db.sqlite3(aunque esto ya esta dentro del .gitignore).

# Comandos que se pueden utilizar:
Para generar registros con base a una seed: python manage.py seedGeneral