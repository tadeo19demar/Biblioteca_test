import unittest
import os
from app import app, db
from modelos.autor import Autor
from modelos.prestamo import Prestamo
from modelos.libro import Libro
from modelos.usuario import Usuario

class BaseTestCase(unittest.TestCase):
    def setUp(self):
        # Configurar SQLite en memoria para pruebas
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

        self.app = app
        self.client = app.test_client()

        with app.app_context():
            db.create_all()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()