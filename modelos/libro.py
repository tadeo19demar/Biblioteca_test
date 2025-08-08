from app import db
from datetime import date

db = SQLAlchemy()

# Tabla de asociación para la relación muchos-a-muchos entre Libros y Autores
libro_autor = db.Table('libro_autor',
                       db.Column('libro_id', db.Integer, db.ForeignKey('libros.id'), primary_key=True),
                       db.Column('autor_id', db.Integer, db.ForeignKey('autores.id'), primary_key=True)
                       )


class Prestamo(db.Model):
    __tablename__ = 'prestamos'

    id = db.Column(db.Integer, primary_key=True)
    fecha_prestamo = db.Column(db.Date, default=date.today, nullable=False)
    fecha_devolucion = db.Column(db.Date, nullable=False)
    estado = db.Column(db.String(20), default='ACTIVO')

    # Claves foráneas corregidas
    libro_id = db.Column(db.Integer, db.ForeignKey('libros.id'), nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)

    # Relaciones corregidas
    libro = db.relationship('Libro', back_populates='prestamos')
    usuario = db.relationship('Usuario', back_populates='prestamos')

    @staticmethod
    def listar():
        return Libro.query.all()

    @staticmethod
    def buscar(id):
        return db.session.get(Libro, id)

    @staticmethod
    def registrar(titulo, isbn, anio_publicacion):
        nuevo_libro = Libro(
            titulo=titulo,
            isbn=isbn,
            anio_publicacion=anio_publicacion
        )
        db.session.add(nuevo_libro)
        db.session.commit()
        return nuevo_libro

    def modificar(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
        db.session.commit()

    def eliminar(self):
        db.session.delete(self)
        db.session.commit()