import phonenumbers
from sqlalchemy import CheckConstraint, String, desc
from sqlalchemy.orm import Mapped, mapped_column, relationship

from constants import NAME_LENGHT, PHONE_LENGHT, PHONE_REGION

from .base import Base
from .equipo.equipo import Equipo


class Cliente(Base):
    """
    Un cliente es la base de una entidad, puede ser una persona singular o empresa,
    este modelo tambien se usa para relacionar a empleados
    """

    __tablename__ = "clientes"

    cliente_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    nombre: Mapped[str] = mapped_column(String(NAME_LENGHT), unique=True)

    # Make validation in the sqlalchemy native way
    telefono: Mapped[str] = mapped_column(
        String(PHONE_LENGHT),
        CheckConstraint(f"char_length(telefono) = {PHONE_LENGHT}"),
    )

    equipos: Mapped[list[Equipo]] = relationship(
        back_populates="propietario", order_by=desc(Equipo.equipo_id)
    )

    @property
    def telefono_format(self):
        """Formatea el numero de telefono de forma local"""
        numero = phonenumbers.parse(self.telefono, PHONE_REGION)
        # El numero de telefono se formate así: ### ### #####
        # pero tambien puede ser formateado así: (###)###-####
        return phonenumbers.format_number(
            numero, phonenumbers.PhoneNumberFormat.NATIONAL
        )
