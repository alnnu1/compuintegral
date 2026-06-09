from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, CheckConstraint
import phonenumbers

from db.models.base import Base
from constants import NAME_LENGHT, PHONE_LENGHT, PHONE_REGION


class Cliente(Base):
    """
    Un cliente es la base de una persona, puede ser estrictamente un cliente
    pero tambien puede ser un empleado o entidad.
    """
    __tablename__ = "clientes"

    def __init__(self, nombre: str, telefono: str):
        self.nombre = nombre
        self.telefono = telefono

    cliente_id: Mapped[int] = mapped_column(
        primary_key=True, autoincrement=True)
    nombre = mapped_column(String(NAME_LENGHT), unique=True, nullable=False)

    telefono = mapped_column(String(PHONE_LENGHT), CheckConstraint(
        f"char_length(telefono) = {PHONE_LENGHT}"), nullable=False)

    def formatted_phone_number(self):
        numero = phonenumbers.parse(self.telefono, PHONE_REGION)
        # The phone number is formatted as follows: ### ### #####
        # but it can also be formatted like this: (###)###-####
        return phonenumbers.format_number(numero,
                                          phonenumbers.PhoneNumberFormat.NATIONAL)

    def __repr__(self):
        return f"Cliente(cliente_id={self.cliente_id}, nombre={self.nombre}, telefono={self.telefono})"
