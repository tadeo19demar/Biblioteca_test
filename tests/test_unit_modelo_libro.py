import pytest
from datetime import datetime
from modelos.libro import Libro
from modelos.autor import Autor


def test_creacion_libro_valido():
    libro = Libro(titulo="Cien años de soledad", isbn="978-0307474728", anio_publicacion=1967)
    assert libro.titulo == "Cien años de soledad"
    assert libro.isbn == "978-0307474728"
    assert libro.anio_publicacion == 1967


def test_titulo_vacio():
    with pytest.raises(ValueError, match="El título no puede estar vacío"):
        Libro(titulo="", isbn="1234567890", anio_publicacion=2020)


def test_isbn_invalido():
    # Formato incorrecto
    with pytest.raises(ValueError, match="ISBN debe tener 10 o 13 dígitos"):
        Libro(titulo="El principito", isbn="123", anio_publicacion=1943)

    # Caracteres no numéricos
    with pytest.raises(ValueError, match="ISBN solo puede contener dígitos"):
        Libro(titulo="Rayuela", isbn="ABC-123456", anio_publicacion=1963)


def test_anio_publicacion_futuro():
    futuro = datetime.now().year + 1
    with pytest.raises(ValueError, match="Año de publicación no puede ser futuro"):
        Libro(titulo="Futuro imposible", isbn="9781234567890", anio_publicacion=futuro)


def test_anio_publicacion_negativo():
    with pytest.raises(ValueError, match="Año de publicación no puede ser negativo"):
        Libro(titulo="Historia antigua", isbn="9781234567891", anio_publicacion=-100)


def test_relacion_autores():
    libro = Libro(titulo="Crónica de una muerte anunciada", isbn="9788437604947", anio_publicacion=1981)
    autor = Autor(nombre="Gabriel García Márquez", nacionalidad="Colombiano")
    libro.autores.append(autor)

    assert autor in libro.autores
    assert libro in autor.libros