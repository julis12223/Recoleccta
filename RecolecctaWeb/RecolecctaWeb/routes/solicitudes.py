from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas
from typing import List, TypedDict

class SolicitudCreateDict(TypedDict):
    id_usuario: int
    direccion: str
    tipo_material: str
    descripcion: str
    estado: str

class SolicitudUpdateDict(TypedDict, total=False):
    direccion: str
    tipo_material: str
    descripcion: str
    estado: str

router = APIRouter(prefix="/solicitudes", tags=["Solicitudes"])

@router.get("/")
def get_solicitudes(db: Session = Depends(get_db)):
    return db.query(models.Solicitud).all()

@router.get("/{id}")
def get_solicitud(id: int, db: Session = Depends(get_db)):
    solicitud = db.query(models.Solicitud).filter(models.Solicitud.id == id).first()
    if not solicitud:
        raise HTTPException(status_code=404, detail="Solicitud no encontrada")
    return solicitud

@router.post("/")
def create_solicitud(solicitud: SolicitudCreateDict, db: Session = Depends(get_db)):
    # Verificar que el usuario existe
    usuario = db.query(models.Usuario).filter(models.Usuario.id == solicitud.get("id_usuario")).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
        
    nueva_solicitud = models.Solicitud(**solicitud)
    db.add(nueva_solicitud)
    db.commit()
    db.refresh(nueva_solicitud)
    return nueva_solicitud

@router.put("/{id}")
def update_solicitud(id: int, solicitud_update: SolicitudUpdateDict, db: Session = Depends(get_db)):
    db_sol = db.query(models.Solicitud).filter(models.Solicitud.id == id).first()
    if not db_sol:
        raise HTTPException(status_code=404, detail="Solicitud no encontrada")
    
    for key, value in solicitud_update.items():
        if value is not None:
            setattr(db_sol, key, value)
    
    db.commit()
    db.refresh(db_sol)
    return db_sol

@router.delete("/{id}")
def delete_solicitud(id: int, db: Session = Depends(get_db)):
    db_sol = db.query(models.Solicitud).filter(models.Solicitud.id == id).first()
    if not db_sol:
        raise HTTPException(status_code=404, detail="Solicitud no encontrada")
    
    db.delete(db_sol)
    db.commit()
    return {"mensaje": f"Solicitud {id} eliminada correctamente"}
