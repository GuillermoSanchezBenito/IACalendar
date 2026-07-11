from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import httpx

app = FastAPI(
    title="Motor de Planificación Inteligente - API",
    description="Backend en local que expone el optimizador de Google OR-Tools y el asistente Ollama.",
    version="0.1.0"
)

# Modelos de validación rápida
class Evento(BaseModel):
    id: Optional[int] = None
    titulo: str
    inicio: str
    fin: str
    tipo: str  # "fijo" o "flexible"

class SolicitudPlanificacion(BaseModel):
    eventos_fijos: List[Evento]
    habits_flexibles: List[str]
    preferencias: Optional[dict] = None

@app.get("/")
def read_root():
    return {
        "status": "online",
        "mensaje": "Servidor del Calendario Inteligente Local activo.",
        "endpoints": {
            "docs": "/docs",
            "optimizar": "/schedule/optimize (POST)",
            "asistir": "/ai/chat (POST)"
        }
    }

@app.post("/schedule/optimize")
def optimizar_horario(solicitud: SolicitudPlanificacion):
    # Prototipo / Esqueleto para Google OR-Tools
    # En desarrollo real en la siguiente fase
    return {
        "mensaje": "Simulación: Motor de optimización OR-Tools invocado con éxito.",
        "solicitud_recibida": solicitud,
        "calendario_propuesto": []
    }

@app.post("/ai/chat")
async def consultar_ia(mensaje_usuario: str):
    # Prototipo para integrar Ollama
    # Conectarse localmente a http://localhost:11434/api/chat
    url_ollama = "http://localhost:11434/api/chat"
    payload = {
        "model": "qwen2.5:3b",  # valor por defecto
        "messages": [
            {"role": "system", "content": "Eres un asistente experto en organización diaria y semanario."},
            {"role": "user", "content": mensaje_usuario}
        ],
        "stream": False
    }
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(url_ollama, json=payload)
            if response.status_code == 200:
                data = response.json()
                return {"respuesta": data.get("message", {}).get("content", "Sin respuesta")}
            else:
                return {
                    "error": f"Ollama respondió con código {response.status_code}",
                    "sugerencia": "Asegúrate de tener Ollama corriendo y el modelo 'qwen2.5:3b' cargado."
                }
    except Exception as e:
        return {
            "error": f"No se pudo conectar a Ollama: {str(e)}",
            "sugerencia": "Verifica que el servicio de Ollama esté ejecutándose en http://localhost:11434."
        }
