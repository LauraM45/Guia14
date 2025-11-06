"""
Módulo: modelo.libro
Define las clases ORM 'Categoria' y 'Libro' y configura la conexión a SQLite.
"""
from pathlib import Path
from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Float,
    ForeignKey,
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

# Directorio de datos
DATA_DIR = Path("datos")
DATA_DIR.mkdir(exist_ok=True)
DB_URL = f"sqlite:///{(DATA_DIR / 'libros.db').as_posix()}"

# Motor y base declarativa
engine = create_engine(DB_URL, echo=False, future=True)
Base = declarative_base()

# Fabricante de sesiones (cada llamada obtiene su propia sesión)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

class Categoria(Base):
    """Categoria de libros (uno-a-muchos)

    Atributos:
        id: clave primaria
        nombre: nombre de la categoría (único)
        libros: relación con los libros
    """
    __tablename__ = "categorias"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String, nullable=False, unique=True)

    libros = relationship("Libro", back_populates="categoria", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Categoria id={self.id} nombre='{self.nombre}'>"

class Libro(Base):
    """Clase ORM que representa la tabla 'libros'."""
    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String, nullable=False)
    autor = Column(String, nullable=False)
    precio = Column(Float, nullable=False)
    categoria_id = Column(Integer, ForeignKey("categorias.id"), nullable=False)

    categoria = relationship("Categoria", back_populates="libros")

    def __repr__(self) -> str:
        return (
            f"<Libro id={self.id} titulo='{self.titulo}' autor='{self.autor}' "
            f"precio={self.precio:.2f} categoria_id={self.categoria_id}>"
        )

# Crear las tablas si no existen
Base.metadata.create_all(engine)
