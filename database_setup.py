from models import Base, engine, SessionLocal, Usuario

# Crear tablas
Base.metadata.create_all(bind=engine)

# Crear usuario admin si no existe
session = SessionLocal()
admin = session.query(Usuario).filter_by(nombre="admin").first()

if not admin:
    nuevo_admin = Usuario(nombre="admin", contrasena="1234")
    session.add(nuevo_admin)
    session.commit()
    print("✅ Base de datos creada con éxito y usuario admin agregado (usuario: admin, contraseña: 1234)")
else:
    print("ℹ️ El usuario admin ya existe.")

session.close()
