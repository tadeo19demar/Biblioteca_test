from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config  # Importar Config directamente

app = Flask(__name__)
app.config.from_object(Config)  # Usar configuración principal
db = SQLAlchemy(app)

# Importar modelos después de inicializar db
from modelos.libro import Libro
from modelos.autor import Autor
from modelos.prestamo import Prestamo
from modelos.usuario import Usuario

if __name__ == '__main__':
    app.run(debug=True)