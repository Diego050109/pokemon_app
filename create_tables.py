from database import Base, engine
from models import Usuario, Busqueda

print("🛠 Creando tablas en PostgreSQL...")
Base.metadata.create_all(bind=engine)
print("✅ Tablas creadas correctamente en la base de datos 'pokemon_db'")
