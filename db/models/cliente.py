from typing import List

import phonenumbers
from sqlalchemy import CheckConstraint, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from constants import NAME_LENGHT, PHONE_LENGHT, PHONE_REGION

from .base import Base
from .equipo.equipo import Equipo


class Cliente(Base):
    """
    Un cliente es la base de una entidad, puede ser una persona o empresa,
    de este modelo deriva el modelo de empleados.
    """

    __tablename__ = "clientes"

    def __init__(self, nombre: str, telefono: str):
        self.nombre = nombre
        self.telefono = telefono

    cliente_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nombre = mapped_column(String(NAME_LENGHT), unique=True, nullable=False)
    telefono = mapped_column(
        String(PHONE_LENGHT),
        CheckConstraint(f"char_length(telefono) = {PHONE_LENGHT}"),
        nullable=False,
    )

    equipos: Mapped[List[Equipo]] = relationship(back_populates="propietario")

    @property
    def telefono_format(self):
        """Formatea el numero de telefono de forma local"""
        numero = phonenumbers.parse(self.telefono, PHONE_REGION)
        # El numero de telefono se formate así: ### ### #####
        # pero tambien puede ser formateado así: (###)###-####
        return phonenumbers.format_number(
            numero, phonenumbers.PhoneNumberFormat.NATIONAL
        )

    def __repr__(self):
        return f"Cliente(cliente_id={self.cliente_id}, nombre={self.nombre}, telefono={self.telefono_format})"
