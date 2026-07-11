# Plan de Desarrollo: MVP de Calendario Inteligente Local

Este es el plan de ruta paso a paso para desarrollar la aplicación de calendario local con FastAPI, React, Google OR-Tools y Ollama.

---

## 📋 Resumen del Enfoque Matemático + IA
1. **El Motor OR-Tools** es matemático y rígido: Dado un conjunto de restricciones (ej. "Trabajo lunes a viernes de 9 a 17", "Estudiar 2 horas", "Gimnasio 3 veces por semana") y prioridades/bloques de energía, encuentra de forma rápida y exacta la mejor combinación horaria.
2. **La IA (Ollama)** aporta el contexto cualitativo: Analiza si el calendario resultante es balanceado, evalúa si es realista basándose en el estado de ánimo/sueño del usuario, traduce el lenguaje natural a comandos estructurados y sugiere modificaciones razonables.

---

## 🛠️ Fase 1: Configuración de Entornos

### 1. Backend (FastAPI)
- Estructurar el directorio `backend/app/`.
- Crear el entorno virtual e instalar las librerías necesarias:
  ```bash
  pip install fastapi uvicorn sqlmodel ortools httpx pydantic
  ```

### 2. Frontend (React + TypeScript)
- Crear el proyecto con Vite desde la carpeta raíz:
  ```bash
  npx -y create-vite@latest frontend --template react-ts
  ```
- Instalar dependencias para el calendario interactivo:
  ```bash
  cd frontend
  npm install @fullcalendar/react @fullcalendar/daygrid @fullcalendar/timegrid @fullcalendar/interaction
  ```

### 3. IA (Ollama)
- Instalar y ejecutar Ollama en local.
- Descargar el modelo sugerido (ej. Qwen 2.5 de 3B o 7B parámetros por su excelente soporte de lógica y español):
  ```bash
  ollama run qwen2.5:3b
  ```

---

## 🗄️ Fase 2: Diseño de Base de Datos (SQLite + SQLModel)

Crear las tablas en el backend (`models.py`) utilizando `SQLModel` para simplificar la validación y el mapeo ORM:

1. **users**: ID, nombre, configuración de bloques preferidos (mañana, tarde, noche).
2. **events**: Título, inicio (datetime), fin (datetime), color, ID de usuario, tipo (fijo/flexible).
3. **habits**: Nombre, duración estimada en minutos, frecuencia semanal, franja horaria preferida (blanda).
4. **constraints**: Tipo (fija/blanda), hora de inicio, hora de fin, días de la semana aplicables.
5. **energy**: Hora (00:00 - 23:00), puntuación de productividad (0 a 100).
6. **sleep**: Fecha, horas de sueño, calidad (1-5), hora de acostarse/levantarse.
7. **ai_history**: Sugerencia textual de la IA, fecha, estado (aceptada/rechazada por el usuario).

---

## 🧮 Fase 3: El Motor Algorítmico (Google OR-Tools)

Implementar el resolvedor en `backend/app/scheduler.py`:

1. **Modelado del tiempo**: Dividir cada día en bloques de 30 minutos (48 bloques por día, 336 por semana).
2. **Variables de decisión**: Variables booleanas para indicar si un hábito/evento flexible se programa en el bloque $t$.
3. **Restricciones Duras (Hard Constraints)**:
   - Evitar solapamientos (ej. no se puede estudiar durante el horario laboral fijo).
   - Bloquear horas fijas de sueño.
4. **Restricciones Blandas y Objetivos (Soft Constraints / Goals)**:
   - Maximizar el agendamiento en bloques con alta puntuación de energía comercial.
   - Dejar bloques libres intermedios (evitar fatiga de reuniones seguidas).
   - Minimizar programar hábitos demandantes (gimnasio, estudio) en zonas donde el usuario declaró baja energía o preferencias negativas.
5. **Ejecución**: El constructor `cp_model.CpModel()` de OR-Tools procesa las variables y devuelve el conjunto de horas óptimo.

---

## 🤖 Fase 4: Integración del Asistente Local (Ollama)

En `backend/app/ai_agent.py` se estructurará la interacción con el LLM:

1. **API Local**: Comunicación vía HTTP con `http://localhost:11434/api/chat`.
2. **System Prompt**: Definir el rol de la IA:
   - "Eres un asistente de productividad personal que evalúa la distribución del tiempo recomendada por un motor matemático. Identifica mejoras cualitativas basándote en la carga de tareas consecutivas, histórico de energía, sueño reciente y hábitos previos."
3. **Flujo de herramientas (Tools - Function Calling)**:
   - Si el usuario dice: "Añade una reunión mañana a las 10", la IA debe retornar una estructura JSON que llame a `crear_evento(titulo="Reunión", inicio="2026-07-12T10:00:00")`.
   - El backend valida el cambio contra el motor OR-Tools antes de aplicarlo.

---

## 🎨 Fase 5: Frontend e Interfaz Gráfica (React)

Construir la pantalla principal con una experiencia fluida y premium:

1. **Panel Lateral Izquierdo**:
   - Ajustes de energía por hora (gráfico simple de barras editables).
   - Selector del estado de ánimo diario 😀 😐 😞 😴.
   - Log de sugerencias de la IA con botones de "Aplicar Cambios" y "Ignorar".
2. **Zona Central del Calendario**:
   - FullCalendar configurado en vista semanal (`timeGridWeek`).
   - Soporte para drag-and-drop para mover tareas de forma manual.
3. **Chat Inteligente flotante**:
   - Para introducir comandos con lenguaje natural ("Quiero hacer gimnasio 3 días esta semana", "Esta semana no quiero reuniones después de las 18:00").

---

## 🚀 Próximos Pasos Recomendados

1. **Paso 1**: Crear la estructura de tablas y endpoints CRUD básicos para eventos y horarios fijos.
2. **Paso 2**: Escribir un prototipo simple de optimización con OR-Tools para distribuir una sola tarea flexible respetando una fija.
3. **Paso 3**: Conectar Ollama con FastAPI para comprobar tiempos de respuesta y formato de salida del modelo local.
