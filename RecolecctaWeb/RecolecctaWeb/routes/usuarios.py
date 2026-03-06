from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas
from typing import List, TypedDict

class UsuarioCreateDict(TypedDict):
    nombre: str
    correo: str
    rol: str
    contraseña: str

class UsuarioUpdateDict(TypedDict, total=False):
    nombre: str
    correo: str
    contraseña: str
    rol: str

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

@router.get("/")
def get_usuarios(db: Session = Depends(get_db)):
    return db.query(models.Usuario).all()

@router.get("/{id}")
def get_usuario(id: int, db: Session = Depends(get_db)):
    usuario = db.query(models.Usuario).filter(models.Usuario.id == id).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario

@router.post("/")
def create_usuario(usuario: UsuarioCreateDict, db: Session = Depends(get_db)):
    # Verificar si el correo ya existe
    db_user = db.query(models.Usuario).filter(models.Usuario.correo == usuario.get("correo")).first()
    if db_user:
        raise HTTPException(status_code=400, detail="El correo ya está registrado")
    
    nuevo_usuario = models.Usuario(**usuario)
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
    return nuevo_usuario

@router.put("/{id}")
def update_usuario(id: int, usuario_update: UsuarioUpdateDict, db: Session = Depends(get_db)):
    db_user = db.query(models.Usuario).filter(models.Usuario.id == id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    for key, value in usuario_update.items():
        if value is not None:
            setattr(db_user, key, value)
    
    db.commit()
    db.refresh(db_user)
    return db_user

@router.delete("/{id}")
def delete_usuario(id: int, db: Session = Depends(get_db)):
    db_user = db.query(models.Usuario).filter(models.Usuario.id == id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    db.delete(db_user)
    db.commit()
    return {"mensaje": f"Usuario {id} eliminado correctamente (incluyendo sus solicitudes)"}
