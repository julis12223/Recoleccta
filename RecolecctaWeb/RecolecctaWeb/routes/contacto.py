from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas
from typing import List, TypedDict

class ContactoCreateDict(TypedDict):
    nombre: str
    correo: str
    mensaje: str

class ContactoUpdateDict(TypedDict, total=False):
    nombre: str
    correo: str
    mensaje: str

router = APIRouter(prefix="/contacto", tags=["Contacto"])

@router.get("/")
def get_contactos(db: Session = Depends(get_db)):
    return db.query(models.Contacto).all()

@router.get("/{id}")
def get_contacto(id: int, db: Session = Depends(get_db)):
    contacto = db.query(models.Contacto).filter(models.Contacto.id == id).first()
    if not contacto:
        raise HTTPException(status_code=404, detail="Mensaje de contacto no encontrado")
    return contacto

@router.post("/")
def create_contacto(contacto: ContactoCreateDict, db: Session = Depends(get_db)):
    nuevo_contacto = models.Contacto(**contacto)
    db.add(nuevo_contacto)
    db.commit()
    db.refresh(nuevo_contacto)
    return nuevo_contacto

@router.put("/{id}")
def update_contacto(id: int, contacto_update: ContactoUpdateDict, db: Session = Depends(get_db)):
    db_con = db.query(models.Contacto).filter(models.Contacto.id == id).first()
    if not db_con:
        raise HTTPException(status_code=404, detail="Mensaje de contacto no encontrado")
    
    for key, value in contacto_update.items():
        if value is not None:
            setattr(db_con, key, value)
    
    db.commit()
    db.refresh(db_con)
    return db_con

@router.delete("/{id}")
def delete_contacto(id: int, db: Session = Depends(get_db)):
    db_con = db.query(models.Contacto).filter(models.Contacto.id == id).first()
    if not db_con:
        raise HTTPException(status_code=404, detail="Mensaje de contacto no encontrado")
    
    db.delete(db_con)
    db.commit()
    return {"mensaje": f"Mensaje {id} eliminado correctamente"}
