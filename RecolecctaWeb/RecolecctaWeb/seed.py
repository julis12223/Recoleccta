from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Usuario, Solicitud, Contacto, Base
from database import SQLALCHEMY_DATABASE_URL

# Crear motor y sesión
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
db = SessionLocal()

def seed():
    print("Insertando datos de prueba...")
    
    # 1. Limpiar datos previos si es necesario (opcional)
    # db.query(Solicitud).delete()
    # db.query(Usuario).delete()
    # db.query(Contacto).delete()

    # 2. Insertar Usuarios
    usuarios = [
        Usuario(nombre="Admin Recoleccta", correo="admin@recoleccta.com", contraseña="admin123", rol="guardián"),
        Usuario(nombre="Ana García", correo="ana@mail.com", contraseña="user123", rol="usuario"),
        Usuario(nombre="Carlos Ruiz", correo="carlos@mail.com", contraseña="user123", rol="usuario"),
        Usuario(nombre="Guardián Norte", correo="norte@recoleccta.com", contraseña="pass123", rol="guardián")
    ]
    
    for u in usuarios:
        # Evitar duplicados por correo
        existente = db.query(Usuario).filter(Usuario.correo == u.correo).first()
        if not existente:
            db.add(u)
    
    db.commit()
    
    # Obtener IDs de usuarios insertados para las solicitudes
    ana = db.query(Usuario).filter(Usuario.correo == "ana@mail.com").first()
    carlos = db.query(Usuario).filter(Usuario.correo == "carlos@mail.com").first()

    # 3. Insertar Solicitudes
    if ana and carlos:
        solicitudes = [
            Solicitud(id_usuario=ana.id, direccion="Calle 10 #45-20", tipo_material="Plástico y Cartón", descripcion="3 bolsas grandes de botellas PET", estado="Pendiente"),
            Solicitud(id_usuario=ana.id, direccion="Calle 10 #45-20", tipo_material="Vidrio", descripcion="Botellas de refresco vacías", estado="Aceptada por Guardián Norte"),
            Solicitud(id_usuario=carlos.id, direccion="Carrera 7 #100-15", tipo_material="Electrónicos", descripcion="Un monitor viejo y cables", estado="Pendiente"),
            Solicitud(id_usuario=carlos.id, direccion="Carrera 7 #100-15", tipo_material="Papel", descripcion="Periódicos viejos", estado="Completada")
        ]
        
        for s in solicitudes:
            db.add(s)

    # 4. Insertar Contactos
    contactos = [
        Contacto(nombre="Marta López", correo="marta@test.com", mensaje="Excelente servicio, me gustaría saber si recogen aceite usado."),
        Contacto(nombre="Jorge Díaz", correo="jorge@test.com", mensaje="¿Tienen cobertura en el barrio El Poblado?")
    ]
    
    for c in contactos:
        db.add(c)

    db.commit()
    print("Base de datos rellena correctamente!")
    db.close()

if __name__ == "__main__":
    seed()
