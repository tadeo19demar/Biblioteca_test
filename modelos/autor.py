from datetime import date
from app import db

class Autor(db.Model):
    __tablename__ = 'autores'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(100), nullable=False)  # Campo obligatorio
    nacionalidad = db.Column(db.String(50), nullable=True)
    fecha_nacimiento = db.Column(db.Date, nullable=True)

    # Relación muchos-a-muchos con Libros (la relación inversa ya existe en el modelo Libro)
    # Los libros del autor estarán disponibles en: autor.libros

    def __repr__(self):
        return f'<Autor {self.nombre}>'

    @staticmethod
    def listar():
        return Autor.query.all()

    @staticmethod
    def buscar(id):
        return db.session.get(Autor, id)

    @staticmethod
    def registrar(nombre, nacionalidad=None, fecha_nacimiento=None):
        nuevo_autor = Autor(
            nombre=nombre,
            nacionalidad=nacionalidad,
            fecha_nacimiento=fecha_nacimiento
        )
        db.session.add(nuevo_autor)
        db.session.commit()
        return nuevo_autor

    def modificar(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
        db.session.commit()

    def eliminar(self):
        db.session.delete(self)
        db.session.commit()
