# Backend: API y Planificación Inteligente

Este es el backend de la aplicación de calendario local, desarrollado con FastAPI y Python.

## Componentes Principales

1. **main.py**: Definición de la API REST.
2. **database.py / models.py**: Gestión de la base de datos SQLite usando SQLModel.
3. **scheduler.py**: Motor de optimización de restricciones con Google OR-Tools (CP-SAT Solver).
4. **ai_agent.py**: Cliente HTTP para comunicarse con el servidor local de Ollama.

## Requisitos e Instalación

Para configurar el entorno virtual e instalar las dependencias:

```bash
# Crear un entorno virtual
python -m venv venv

# Activar el entorno virtual (en Windows)
.\venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

## Ejecución del Servidor

```bash
uvicorn app.main:app --reload
```

El servidor web interactivo de FastAPI estará disponible en `http://127.0.0.1:8000` y la documentación interactiva en `http://127.0.0.1:8000/docs`.
