from sqlalchemy import Column, Integer, String, Enum, ForeignKey, Text, DateTime
from sqlalchemy.orm import relationship
from database import Base
import datetime

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    correo = Column(String(100), unique=True, nullable=False, index=True)
    contraseña = Column(String(255), nullable=False)
    rol = Column(Enum('usuario', 'guardián'), nullable=False)

    solicitudes = relationship("Solicitud", back_populates="usuario", cascade="all, delete-orphan")

class Solicitud(Base):
    __tablename__ = "solicitudes"

    id = Column(Integer, primary_key=True, index=True)
    id_usuario = Column(Integer, ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False)
    direccion = Column(String(255), nullable=False)
    tipo_material = Column(String(100), nullable=False)
    descripcion = Column(Text)
    estado = Column(String(50), default="Pendiente")
    fecha = Column(DateTime, default=datetime.datetime.utcnow)

    usuario = relationship("Usuario", back_populates="solicitudes")

class Contacto(Base):
    __tablename__ = "contacto"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    correo = Column(String(100), nullable=False)
    mensaje = Column(Text, nullable=False)
    fecha = Column(DateTime, default=datetime.datetime.utcnow)
