# AgencyX - Plataforma de Servicios Digitales

AgencyX es una aplicación web responsiva construida con Flask y Python. Implementa un sistema de navegación dinámica y estructurada para una agencia de desarrollo y diseño moderno, utilizando Bootstrap 5 para el diseño de componentes y estilos CSS personalizados para lograr una identidad visual premium con animaciones y microinteracciones de interfaz de usuario.

---

## 🛠️ Tecnologías Utilizadas

- **Backend:** Python 3 + Flask 3.1.3 (Framework ligero para desarrollo web en Python).
- **Frontend / Plantillas:** Jinja2 (Motor de renderizado y herencia de layouts en Flask).
- **Estilos:** Bootstrap 5.3.3 (Framework CSS para diseño responsivo) + CSS3 Personalizado (animaciones de hover, degradados premium y microinteracciones).
- **Iconografía:** FontAwesome 6 (Iconos vectoriales).

---

## 📁 Estructura del Proyecto

A continuación se detalla la arquitectura de directorios del proyecto:

```text
app_flask/
│
├── app.py                # Archivo principal de ejecución de Flask y definición de rutas.
├── requirements.txt      # Archivo de dependencias del proyecto.
│
├── static/               # Directorio para recursos estáticos del cliente.
│   ├── css/
│   │   └── styles.css    # Estilos CSS personalizados (complemento de Bootstrap).
│   └── img/              # Carpeta destinada a las imágenes locales de la plataforma.
│
└── templates/            # Vistas HTML estructuradas por herencia Jinja2.
    ├── layout.html       # Plantilla base con Bootstrap CDN, Navbar y Footer común.
    ├── home.html         # Página de inicio con banner Hero y características clave.
    ├── about.html        # Página de la empresa con métricas e información del equipo.
    ├── services.html     # Página de catálogo de servicios y tabla de precios interactiva.
    ├── contact.html      # Formulario de contacto glassmorphic con mensajes flash de éxito.
    └── user.html         # Página dinámica para visualización de perfiles de usuario.
```

---

## 🚀 Instrucciones de Ejecución

Sigue estos pasos para instalar y ejecutar el servidor de desarrollo localmente:

### 1. Requisitos Previos
Asegúrate de tener instalado Python 3 y pip en tu sistema.

### 2. Clonar o acceder al proyecto
Abre una terminal o consola de comandos en la carpeta raíz del proyecto (`app_flask`).

### 3. Configurar el Entorno Virtual (Recomendado)
- **En Windows:**
  ```bash
  # Crear el entorno virtual
  python -m venv venv
  # Activar el entorno virtual
  .\venv\Scripts\activate
  ```
- **En macOS / Linux:**
  ```bash
  # Crear el entorno virtual
  python3 -m venv venv
  # Activar el entorno virtual
  source venv/bin/activate
  ```

### 4. Instalar las Dependencias
Una vez activado el entorno virtual, instala los paquetes requeridos desde `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 5. Ejecutar la Aplicación
Inicia el servidor local ejecutando el script principal `app.py`:
```bash
python app.py
```
El servidor levantará en `http://127.0.0.1:5000/`. Abre este enlace en tu navegador.

---

## 🌐 Rutas Disponibles

La aplicación cuenta con 5 controladores principales de ruta:

| Ruta | Método | Descripción | Vista / Template |
| :--- | :--- | :--- | :--- |
| `/` | `GET` | Página de Inicio. Muestra la introducción de la agencia y accesos directos. | `home.html` |
| `/about` | `GET` | Información corporativa, misión, visión y perfiles biográficos del equipo. | `about.html` |
| `/services` | `GET` | Detalle de los servicios profesionales prestados y tabla comparativa de precios. | `services.html` |
| `/contact` | `GET`, `POST` | Información de contacto física, mapa y formulario con alertas flash ante envíos válidos. | `contact.html` |
| `/usuario/<username>` | `GET` | Actividad de profundización. Carga una vista de perfil personalizada según el nombre en la URL. | `user.html` |

---

## 📸 Capturas de Pantalla

A continuación se marcan las secciones destinadas a las capturas de pantalla de la interfaz:

### 1. Página de Inicio (Home)
[imagen - Vista de inicio mostrando el Banner Hero con gradientes interactivos y el menú de navegación]

### 2. Página Quiénes Somos (About)
[imagen - Sección corporativa mostrando las tarjetas de presentación del equipo y métricas de desempeño]

### 3. Página de Servicios
[imagen - Catálogo de servicios responsivo con hover animado y tablas de planes de precios]

### 4. Formulario de Contacto
[imagen - Vista del formulario de envío estilo glassmorphic y ejemplo del banner flash de confirmación de éxito]

### 5. Ruta Dinámica de Usuario
[imagen - Tarjeta de perfil generada dinámicamente al acceder a la ruta de usuario /usuario/Alex]
