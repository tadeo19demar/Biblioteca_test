import pytest
from modelos.autor import Autor


def test_creacion_autor_valido():
    autor = Autor(nombre="Isabel Allende", nacionalidad="Chilena")
    assert autor.nombre == "Isabel Allende"
    assert autor.nacionalidad == "Chilena"


def test_nombre_autor_vacio():
    with pytest.raises(ValueError, match="Nombre del autor no puede estar vacío"):
        Autor(nombre="", nacionalidad="Peruano")


def test_nombre_autor_demasiado_largo():
    nombre = "A" * 256
    with pytest.raises(ValueError, match="Nombre excede longitud máxima"):
        Autor(nombre=nombre, nacionalidad="Argentino")


def test_nacionalidad_vacia():
    with pytest.raises(ValueError, match="Nacionalidad no puede estar vacía"):
        Autor(nombre="Pablo Neruda", nacionalidad="")


def test_metodo_obras_publicadas():
    autor = Autor(nombre="Julio Cortázar", nacionalidad="Argentino")
    libro1 = Libro(titulo="Rayuela", isbn="9788437604992", anio_publicacion=1963)
    libro2 = Libro(titulo="Bestiario", isbn="9788437605005", anio_publicacion=1951)
    autor.libros.extend([libro1, libro2])

    assert autor.obras_publicadas() == 2