# 🚀 Star Wars API Backend

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-1.4+-orange.svg)](https://www.sqlalchemy.org/)

## 📋 Descripción del Proyecto

API REST desarrollada como parte del bootcamp Full-Stack de 4Geeks Academy. Este proyecto implementa un sistema de gestión de datos del universo Star Wars, permitiendo a los usuarios interactuar con personajes, planetas y mantener una lista de favoritos.

## ⚙️ Características Principales

- 👤 **Gestión de Usuarios**
  - Registro y autenticación
  - Perfiles personalizables
  - Sistema de favoritos
- 🌍 **Planetas y Personajes**
  - CRUD completo de recursos
  - Búsqueda y filtrado
  - Relaciones entre entidades
- 🔧 **Características Técnicas**
  - Arquitectura RESTful
  - Persistencia con SQLite
  - Migraciones automáticas

## 🛠️ Tecnologías Utilizadas

- **Backend**: Python, Flask, SQLAlchemy
- **Base de Datos**: SQLite
- **Herramientas**: DBeaver, Postman
- **Control de Versiones**: Git, GitHub

## 🚀 Instalación y Uso

### Prerequisitos
- Python 3.8+
- pip
- Git

### Pasos de Instalación

1. **Clonar el repositorio**
```bash
git clone https://github.com/tu-usuario/starwars-api.git
cd starwars-api
```

2. **Configurar el entorno virtual**
```bash
pipenv install
pipenv shell
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar variables de entorno**
```bash
echo "FLASK_APP=src/app.py
FLASK_ENV=development
DATABASE_URL=sqlite:///starwars.db" > .env
```

5. **Inicializar la base de datos**
```bash
flask db init
flask db migrate
flask db upgrade
```

## 📚 Documentación API

### Endpoints de Usuario
| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | /user | Listar usuarios |
| GET | /user/{id} | Obtener usuario |
| POST | /user | Crear usuario |
| PUT | /user/{id} | Actualizar usuario |
| DELETE | /user/{id} | Eliminar usuario |

### Endpoints de Planetas y Personajes
| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | /planet | Listar planetas |
| POST | /planet | Crear planeta |
| GET | /character | Listar personajes |
| POST | /character | Crear personaje |

## 🎯 Demostración

![Demo de la API](./img/dbeaver_8Y3uFXBZjX.png)


![Demo de la API](./img/Postman_rArP3MlmoM.png)


![Demo de la API](./img/dbeaver_uE814QkB4V.png)




## 📫 Contacto

- LinkedIn: [Tu perfil de LinkedIn](https://www.linkedin.com/in/pablo-ezeta/)
- GitHub: [Tu perfil de GitHub](https://github.com/dzulha)
- Email: pablo.ezeta.watts@gmail.com

