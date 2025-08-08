import pytest
from datetime import date, timedelta
from modelos.prestamo import Prestamo
from modelos.libro import Libro
from modelos.usuario import Usuario


def test_creacion_prestamo_valido():
    with app.app_context():
        usuario = Usuario(nombre="María García", email="maria@example.com")
        libro = Libro(titulo="La ciudad y los perros", isbn="9788437605012", anio_publicacion=1963)

        prestamo = Prestamo(
            usuario=usuario,
            libro=libro,
            fecha_prestamo=date.today(),
            fecha_devolucion=date.today() + timedelta(days=14)
        )

        db.session.add_all([usuario, libro, prestamo])
        db.session.commit()

        assert prestamo.estado == "ACTIVO"

def test_fechas_invalidas():
    with pytest.raises(ValueError, match="Fecha de devolución no puede ser anterior al préstamo"):
        Prestamo(
            fecha_prestamo=date(2023, 6, 1),
            fecha_devolucion=date(2023, 5, 1)
        )


def test_devolucion_retrasada():
    prestamo = Prestamo(
        fecha_prestamo=date(2023, 1, 1),
        fecha_devolucion=date(2023, 1, 20)  # 19 días después
    )
    assert prestamo.dias_retraso() == 5  # Asumiendo 15 días de plazo


def test_libro_no_disponible():
    libro = Libro(titulo="Cien años de soledad", isbn="9780307474728", anio_publicacion=1967)
    libro.disponible = False

    with pytest.raises(ValueError, match="Libro no disponible para préstamo"):
        Prestamo(libro=libro)