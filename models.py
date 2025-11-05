from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base  # Importa la conexión y Base desde database.py

# 🧍 Modelo de Usuario
class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, nullable=False)
    contrasena = Column(String, nullable=False)
    busquedas = relationship("Busqueda", back_populates="usuario")

# 🔍 Modelo de Búsqueda
class Busqueda(Base):
    __tablename__ = "busquedas"

    id = Column(Integer, primary_key=True, index=True)
    termino = Column(String, nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    usuario = relationship("Usuario", back_populates="busquedas")
