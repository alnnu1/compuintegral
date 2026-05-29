from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, CheckConstraint

from db.models.base import Base
from constraints import name_lenght, telephone_lenght


class Cliente(Base):
    __tablename__ = "cliente"

    def __init__(self, nombre: str, telefono: str):
        self.nombre = nombre
        self.telefono = telefono

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nombre = mapped_column(String(name_lenght), unique=True)
    telefono = mapped_column(String(telephone_lenght), CheckConstraint(
        f"char_length(telefono) = {telephone_lenght}"), unique=True)

    def __repr__(self):
        return f"Cliente(id={self.id}, nombre={self.nombre}, telefono={self.telefono})"
