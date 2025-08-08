from datetime import date, timedelta
from modelos.usuario import Usuario  # Asumiendo que existe este modelo
from modelos.libro import Libro  # Asumiendo que existe este modelo
from modelos.prestamo import Prestamo  # Asumiendo que existe este modelo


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

    @staticmethod
    def listar():
        return Prestamo.query.all()

    @staticmethod
    def buscar(id):
        return db.session.get(Prestamo, id)

    @staticmethod
    def registrar(libro_id, usuario_id, fecha_prestamo=None, fecha_devolucion=None):
        """
        Crea un nuevo préstamo con validación de fechas
        """
        # Validar fechas
        if fecha_prestamo and fecha_prestamo > date.today():
            raise ValueError("La fecha de préstamo no puede ser futura")

        if fecha_devolucion:
            if fecha_prestamo and fecha_devolucion < fecha_prestamo:
                raise ValueError("La fecha de devolución no puede ser anterior al préstamo")
            if fecha_devolucion > date.today():
                raise ValueError("La fecha de devolución no puede ser futura")

        nuevo_prestamo = Prestamo(
            libro_id=libro_id,
            usuario_id=usuario_id,
            fecha_prestamo=fecha_prestamo or date.today(),
            fecha_devolucion=fecha_devolucion
        )
        db.session.add(nuevo_prestamo)
        db.session.commit()
        return nuevo_prestamo

    def modificar(self, **kwargs):
        """
        Modifica un préstamo existente con validación de fechas
        """
        # Obtener valores actuales y nuevos
        nueva_fecha_prestamo = kwargs.get('fecha_prestamo', self.fecha_prestamo)
        nueva_fecha_devolucion = kwargs.get('fecha_devolucion', self.fecha_devolucion)

        # Validar fechas
        if nueva_fecha_prestamo and nueva_fecha_prestamo > date.today():
            raise ValueError("La fecha de préstamo no puede ser futura")

        if nueva_fecha_devolucion:
            if nueva_fecha_prestamo and nueva_fecha_devolucion < nueva_fecha_prestamo:
                raise ValueError("La fecha de devolución no puede ser anterior al préstamo")
            if nueva_fecha_devolucion > date.today():
                raise ValueError("La fecha de devolución no puede ser futura")

        # Actualizar campos
        for key, value in kwargs.items():
            setattr(self, key, value)
        db.session.commit()

    def eliminar(self):
        db.session.delete(self)
        db.session.commit()

    def marcar_devuelto(self):
        """Marca el préstamo como devuelto con la fecha actual"""
        if not self.fecha_devolucion:
            self.fecha_devolucion = date.today()
            db.session.commit()