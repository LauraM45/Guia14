"""
Módulo: controlador.operaciones
Implementa operaciones CRUD con transacciones seguras para Categoria y Libro.
Cada función abre su propia sesión, hace commit o rollback según corresponda y
cierra la sesión en finally.
"""
from typing import Iterable, Optional, List
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select, update, delete
from sqlalchemy.orm import selectinload
from modelo.libro import Categoria, Libro, SessionLocal

# ---------- Categorias ----------

def crear_categoria(nombre: str) -> Optional[Categoria]:
    session = SessionLocal()
    try:
        cat = Categoria(nombre=nombre)
        session.add(cat)
        session.commit()
        session.refresh(cat)
        print(f"Categoria creada: {cat}")
        return cat
    except SQLAlchemyError as e:
        session.rollback()
        print("Error creando categoría. Rollback.")
        print("Detalle:", e)
        return None
    finally:
        session.close()

def listar_categorias() -> List[Categoria]:
    session = SessionLocal()
    try:
        stmt = select(Categoria).order_by(Categoria.id.asc())
        categorias = session.scalars(stmt).all()
        for c in categorias:
            _ = c.libros  # fuerza carga antes de cerrar sesión
        return categorias
    finally:
        session.close()

def buscar_categoria_por_nombre(nombre: str) -> Optional[Categoria]:
    session = SessionLocal()
    try:
        stmt = select(Categoria).options(selectinload(Categoria.libros)).where(Categoria.nombre == nombre)
        return session.scalars(stmt).first()
    finally:
        session.close()

def eliminar_categoria(nombre: str) -> int:
    session = SessionLocal()
    try:
        stmt = delete(Categoria).where(Categoria.nombre == nombre)
        result = session.execute(stmt)
        session.commit()
        return result.rowcount or 0
    except SQLAlchemyError as e:
        session.rollback()
        print("Error eliminando categoría. Rollback.")
        print("Detalle:", e)
        return 0
    finally:
        session.close()

# ---------- Libros ----------

def agregar_libro(titulo: str, autor: str, precio: float, categoria_nombre: str) -> Optional[Libro]:
    session = SessionLocal()
    try:
        stmt = select(Categoria).where(Categoria.nombre == categoria_nombre)
        categoria = session.scalars(stmt).first()
        if categoria is None:
            categoria = Categoria(nombre=categoria_nombre)
            session.add(categoria)
            session.flush()
        nuevo = Libro(titulo=titulo, autor=autor, precio=precio, categoria=categoria)
        session.add(nuevo)
        session.commit()
        session.refresh(nuevo)
        print(f"Agregado: {nuevo}")
        return nuevo
    except SQLAlchemyError as e:
        session.rollback()
        print("Error al agregar libro. Transacción revertida.")
        print("Detalle:", e)
        return None
    finally:
        session.close()

def listar_libros() -> List[Libro]:
    session = SessionLocal()
    try:
        stmt = select(Libro).options(selectinload(Libro.categoria)).order_by(Libro.id.asc())
        return session.scalars(stmt).all()
    finally:
        session.close()

def buscar_por_categoria(nombre_categoria: str) -> List[Libro]:
    session = SessionLocal()
    try:
        stmt = (
            select(Libro)
            .options(selectinload(Libro.categoria))
            .join(Libro.categoria)
            .where(Categoria.nombre == nombre_categoria)
            .order_by(Libro.titulo.asc())
        )
        return session.scalars(stmt).all()
    finally:
        session.close()

def actualizar_precio(titulo: str, nuevo_precio: float) -> bool:
    session = SessionLocal()
    try:
        stmt = (
            update(Libro)
            .where(Libro.titulo == titulo)
            .values(precio=nuevo_precio)
        )
        result = session.execute(stmt)
        session.commit()
        return result.rowcount > 0
    except SQLAlchemyError as e:
        session.rollback()
        print("Error en actualización. Transacción revertida.")
        print("Detalle:", e)
        return False
    finally:
        session.close()

def eliminar_por_titulo(titulo: str) -> int:
    session = SessionLocal()
    try:
        stmt = delete(Libro).where(Libro.titulo == titulo)
        result = session.execute(stmt)
        session.commit()
        return result.rowcount or 0
    except SQLAlchemyError as e:
        session.rollback()
        print("Error en eliminación. Transacción revertida.")
        print("Detalle:", e)
        return 0
    finally:
        session.close()
