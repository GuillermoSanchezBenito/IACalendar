# Calendar Inteligente Local (Asistente de Horarios)

⚠️ **Proyecto en fase inicial de desarrollo.**

Este es un proyecto de calendario que optimiza tu tiempo y te asiste de forma inteligente de manera 100% local, sin depender de servicios en la nube ni APIs externas.

---

## 📊 Estado del Proyecto

- **Estructura del Proyecto e Inicio**: ✅ Completado
- **Configuración de Control de Versiones (Git)**: ✅ Completado
- **Esqueleto del Backend (FastAPI)**: 🚧 En Progreso (Shell inicial creado)
- **Base de Datos (SQLModel + SQLite)**: ❌ Pendiente
- **Motor de Optimización (Google OR-Tools)**: ❌ Pendiente
- **Integración con IA (Ollama/Qwen)**: ❌ Pendiente
- **Frontend (React + FullCalendar)**: ❌ Pendiente

---

## 🛠️ Tecnologías Utilizadas

- **Frontend**: React + TypeScript + Vite + FullCalendar + CSS
- **Backend**: FastAPI + Python 3.10+
- **Motor de Optimización**: Google OR-Tools
- **IA Local**: Ollama (Sugerido: `qwen2.5:3b`)
- **Base de Datos**: SQLite + SQLModel

---

## 📁 Estructura del Repositorio

```
App de Calendar/
├── backend/                  # FastAPI backend, OR-Tools, SQLite
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py           # API principal (FastAPI)
│   │   └── ...
│   ├── requirements.txt      # Dependencias de Python
│   └── README.md
├── frontend/                 # React frontend
│   └── README.md
├── .env.example              # Plantilla para variables de entorno
├── .gitignore                # Reglas de exclusión para Git (Node/Python)
├── LICENSE                   # Licencia del proyecto (MIT)
├── proyecto.txt              # Definición técnica y arquitectura
├── plan_de_desarrollo.md     # Hoja de ruta para implementación en fases
└── README.md                 # Este archivo
```

---

## 🚦 Configuración de Git y Buenas Prácticas de GitHub

Si estás publicando este proyecto en GitHub, sigue estas recomendaciones:

1. **Protección de la Rama Principal (`main`)**:
   - En GitHub, ve a `Settings → Branches → Add branch ruleset`.
   - Activa `Prevent force pushes` y `Prevent branch deletion` para evitar accidentes.

2. **Flujo de Ramas**:
   - Evita trabajar directamente sobre `main`.
   - Utiliza ramas funcionales como:
     * `feature/backend`
     * `feature/optimizer`
     * `feature/frontend`

3. **Variables de Entorno**:
   - Modifica el archivo `.env.example` según tus necesidades locales y guárdalo como `.env`.
   - **¡ATENCIÓN!** Nunca subas el archivo `.env` a GitHub. Ya está ignorado por defecto en `.gitignore`.

4. **Commits Claros**:
   - Realiza commits pequeños y descriptivos (ej. `Add backend skeleton config`, `Create gitignore configurations`).

---

## 📄 Licencia

Este proyecto está bajo la Licencia **MIT**. Consulta el archivo [LICENSE](file:///c:/Users/sunas/Desktop/App%20de%20Calendar/LICENSE) para más detalles.
