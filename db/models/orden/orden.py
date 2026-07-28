from sqlalchemy import DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from constants import DESCRIPTION_LENGHT

from ..base import Base
from ..equipo import Equipo


class Orden(Base):
    """
    Representa una orden de servicio, el cual contiene el equipo y el cliente
    en cuestión, tambien presenta una descripción de la orden y su estado
    presente, ya sea entregado, o en espera.
    """

    __tablename__ = "ordenes"

    def __init__(self, equipo: Equipo, problema: str):
        self.equipo = equipo
        self.problema = problema

    orden_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    # TODO: Registrar el empleado ID que lo creo

    equipo_id: Mapped[int] = mapped_column(ForeignKey("equipos.equipo_id"))
    equipo: Mapped[Equipo] = relationship(lazy="joined")

    fecha_ingreso: Mapped[DateTime] = mapped_column(
        DateTime, server_default=func.now(), nullable=False
    )

    @property
    def fecha_ingreso_format(self):
        """Formatea la fecha de ingreso de la orden"""

        # return str(self.fecha_ingreso.strftime("%m/%d/%Y %I:%M %p"))
        return str(self.fecha_ingreso)

    # Description describing the fault's that the device have or may have
    problema = mapped_column(String(DESCRIPTION_LENGHT), nullable=False)
