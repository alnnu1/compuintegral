from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, CheckConstraint

from db.models.base import Base
from constraints import name_lenght, phone_number_lenght


class Cliente(Base):
    __tablename__ = "clientes"

    def __init__(self, nombre: str, telefono: str):
        self.nombre = nombre
        self.telefono = telefono

    cliente_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nombre = mapped_column(String(name_lenght), unique=True, nullable=False)

    # TODO: Implement a get property for proper format for phone numbers
    telefono = mapped_column(String(phone_number_lenght), CheckConstraint(
        f"char_length(telefono) = {phone_number_lenght}"), nullable=False)

    def __repr__(self):
        return f"Cliente(cliente_id={self.cliente_id}, nombre={self.nombre}, telefono={self.telefono})"
