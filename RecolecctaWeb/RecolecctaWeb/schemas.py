from typing import Optional, List
from datetime import datetime
from enum import Enum

class RolEnum(str, Enum):
    usuario = "usuario"
    guardian = "guardián"

# --- USUARIOS ---
class UsuarioBase:
    def __init__(self, nombre: str, correo: str, rol: RolEnum):
        self.nombre = nombre
        self.correo = correo
        self.rol = rol

class UsuarioCreate(UsuarioBase):
    def __init__(self, nombre: str, correo: str, rol: RolEnum, contraseña: str):
        super().__init__(nombre, correo, rol)
        self.contraseña = contraseña

class UsuarioUpdate:
    def __init__(self, nombre: Optional[str] = None, correo: Optional[str] = None, contraseña: Optional[str] = None, rol: Optional[RolEnum] = None):
        self.nombre = nombre
        self.correo = correo
        self.contraseña = contraseña
        self.rol = rol

class UsuarioSchema(UsuarioBase):
    def __init__(self, id: int, nombre: str, correo: str, rol: RolEnum):
        super().__init__(nombre, correo, rol)
        self.id = id

# --- SOLICITUDES ---
class SolicitudBase:
    def __init__(self, direccion: str, tipo_material: str, descripcion: Optional[str] = None, estado: Optional[str] = "Pendiente"):
        self.direccion = direccion
        self.tipo_material = tipo_material
        self.descripcion = descripcion
        self.estado = estado

class SolicitudCreate(SolicitudBase):
    def __init__(self, id_usuario: int, direccion: str, tipo_material: str, descripcion: Optional[str] = None, estado: Optional[str] = "Pendiente"):
        super().__init__(direccion, tipo_material, descripcion, estado)
        self.id_usuario = id_usuario

class SolicitudUpdate:
    def __init__(self, direccion: Optional[str] = None, tipo_material: Optional[str] = None, descripcion: Optional[str] = None, estado: Optional[str] = None):
        self.direccion = direccion
        self.tipo_material = tipo_material
        self.descripcion = descripcion
        self.estado = estado

class SolicitudSchema(SolicitudBase):
    def __init__(self, id: int, id_usuario: int, fecha: datetime, direccion: str, tipo_material: str, descripcion: Optional[str] = None, estado: Optional[str] = "Pendiente"):
        super().__init__(direccion, tipo_material, descripcion, estado)
        self.id = id
        self.id_usuario = id_usuario
        self.fecha = fecha

# --- CONTACTO ---
class ContactoBase:
    def __init__(self, nombre: str, correo: str, mensaje: str):
        self.nombre = nombre
        self.correo = correo
        self.mensaje = mensaje

class ContactoCreate(ContactoBase):
    pass

class ContactoSchema(ContactoBase):
    def __init__(self, id: int, fecha: datetime, nombre: str, correo: str, mensaje: str):
        super().__init__(nombre, correo, mensaje)
        self.id = id
        self.fecha = fecha
