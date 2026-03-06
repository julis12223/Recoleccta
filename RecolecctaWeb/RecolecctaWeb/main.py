from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routes import usuarios, solicitudes, contacto
import uvicorn

# Crear tablas en la DB si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="RecolecctaAPI",
    version="2.0.0",
    description="API REST Profesional - Gestión de Recolección de Residuos"
)

# Configuración de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir los routers
app.include_router(usuarios.router)
app.include_router(solicitudes.router)
app.include_router(contacto.router)

@app.get("/", tags=["Info"])
async def root():
    return {
        "mensaje": "API Recoleccta Online ✅",
        "docs": "/docs",
        "endpoints": ["/usuarios", "/solicitudes", "/contacto"]
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)