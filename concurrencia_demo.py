"""
Demostración de concurrencia: varios hilos insertan libros simultáneamente.
Se usa Lock para proteger add + commit.
"""
import threading
from time import sleep
from threading import Lock
from random import uniform

from modelo.libro import Libro, SessionLocal
from controlador import operaciones

lock = Lock()

def agregar_concurrente(titulo: str, autor: str, precio: float, categoria: str, pausa: float = 0.1) -> None:
    session = SessionLocal()
    try:
        with lock:
            # Usar la función de controlador sería posible pero abrimos sesión local para mostrar patrón
            # Sincronizamos la sección crítica: add + commit
            from modelo.libro import Categoria
            # obtener o crear categoría localmente
            stmt = session.query(Categoria).filter(Categoria.nombre == categoria).first()
            if not stmt:
                cat = Categoria(nombre=categoria)
                session.add(cat)
                session.flush()
            nuevo = Libro(titulo=titulo, autor=autor, precio=precio, categoria=cat if not stmt else stmt)
            session.add(nuevo)
            session.commit()
            session.refresh(nuevo)
            print(f"[{threading.current_thread().name}] Agregado: {nuevo}")
        sleep(pausa)
    except Exception as e:
        session.rollback()
        print(f"[{threading.current_thread().name}] Error. Rollback.")
        print("Detalle:", e)
    finally:
        session.close()

if __name__ == "__main__":
    hilos = []
    datos = [
        ("Refactoring", "Martin Fowler", 50.0, "Arquitectura"),
        ("Clean Architecture", "Robert C. Martin", 48.0, "Arquitectura"),
        ("Design Patterns", "GoF", 60.0, "Patrones"),
        ("The Pragmatic Programmer", "Hunt & Thomas", 44.0, "Práctica"),
        ("Effective Python", "Brett Slatkin", 42.0, "Python"),
    ]

    for i, (t, a, p, c) in enumerate(datos, start=1):
        pausa = round(uniform(0.05, 0.2), 3)
        h = threading.Thread(target=agregar_concurrente, name=f"Hilo-{i}", args=(t, a, p, c, pausa))
        hilos.append(h)
        h.start()

    for h in hilos:
        h.join()

    # Comprobación final usando el controlador
    print("\nListado final:")
    for libro in operaciones.listar_libros():
        print(libro)
