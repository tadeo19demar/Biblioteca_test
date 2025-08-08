

from app import db


class Usuario(db.Model):
    __tablename__ = 'usuarios'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)

    prestamos = db.relationship('Prestamo', back_populates='usuario')

    @staticmethod
    def registrar(nombre, email):
        nuevo_usuario = Usuario(nombre=nombre, email=email)
        db.session.add(nuevo_usuario)
        db.session.commit()
        return nuevo_usuario

    def modificar(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key):  # Validación de atributos
                setattr(self, key, value)
        db.session.commit()

    def eliminar(self):
            db.session.delete(self)
            db.session.commit()