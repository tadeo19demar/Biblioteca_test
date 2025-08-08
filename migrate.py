from app import app
from extensions import db  # Cambiar aquí
from modelos.libro import Libro
from modelos.autor import Autor
from modelos.prestamo import Prestamo
from modelos.usuario import Usuario

with app.app_context():
    db.create_all()