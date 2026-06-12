from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from db.models.base import Base


class Marca(Base):
    """
    Representa alguna marca de dispositivo, para agregar una capa de
    protección al momento de agregar una marca a un equipo.
    """
    __tablename__ = "marcas"

    def __init__(self, nombre: String):
        self.nombre = nombre

    marca_id: Mapped[int] = mapped_column(
        primary_key=True, autoincrement=True)

    nombre = mapped_column(String(100), unique=True, nullable=False)

    def __repr__(self):
        return f"Marca(marca_id={self.marca_id}, nombre={self.nombre})"
