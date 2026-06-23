# Proyecto B · Aplicación segura

Aplicación Flask y MySQL con autenticación y gestión de publicaciones.

## Controles de seguridad

- Contraseñas almacenadas con bcrypt.
- Consultas SQL parametrizadas.
- Formularios validados y protegidos con tokens CSRF.
- Contenido de publicaciones sanitizado contra XSS.
- Cookies de sesión `HttpOnly` y `SameSite=Lax`.
- Eliminación de publicaciones limitada a su propietario.

## Estructura

```text
proyecto_b_seguro/
├── .github/workflows/ Flujo de verificación para GitHub Actions
├── templates/       Vistas HTML
├── .env.example     Variables de entorno de ejemplo
├── app.py           Rutas y arranque de Flask
├── config.py        Configuración centralizada
├── db.py            Conexión y recursos de MySQL
├── forms.py         Formularios, validación y CSRF
├── models.py        Consultas parametrizadas
└── requirements.txt Dependencias
```

GitHub reconocerá el flujo de `.github/workflows` cuando esta carpeta se publique
como la raíz de su propio repositorio.

El archivo `.env` real y la carpeta `__pycache__` no deben subirse al repositorio.

## Ejecución

Importe primero `../base_datos/proyecto_b.sql` en MySQL. Después ejecute:

```powershell
cd proyecto_b_seguro
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python app.py
```

Abra `http://127.0.0.1:5001`.
