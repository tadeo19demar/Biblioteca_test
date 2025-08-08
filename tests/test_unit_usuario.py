import pytest
from modelos.usuario import Usuario


def test_creacion_usuario_valido():
    usuario = Usuario(nombre="Carlos Fuentes", email="c.fuentes@example.com")
    assert usuario.nombre == "Carlos Fuentes"
    assert usuario.email == "c.fuentes@example.com"


def test_email_invalido():
    with pytest.raises(ValueError, match="Formato de email inválido"):
        Usuario(nombre="Juan Rulfo", email="juanrulfo")

    with pytest.raises(ValueError, match="Formato de email inválido"):
        Usuario(nombre="Octavio Paz", email="octavio@")


def test_maximo_prestamos():
    usuario = Usuario(nombre="Sor Juana Inés", email="sorjuana@example.com")
    for _ in range(5):
        usuario.agregar_prestamo()

    with pytest.raises(ValueError, match="Límite de préstamos alcanzado"):
        usuario.agregar_prestamo()


def test_moroso():
    usuario = Usuario(nombre="Miguel Ángel", email="miguel@example.com")
    usuario.prestamos_vencidos = 3

    assert usuario.es_moroso() is True