from sqlalchemy import DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from constants import DESCRIPTION_LENGHT
from db.models.equipo import Equipo

from .base import Base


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

    equipo_id: Mapped[int] = mapped_column(ForeignKey("equipos.equipo_id"))
    equipo: Mapped[Equipo] = relationship(lazy="joined")

    # See why use func.now() instead of the native function
    fecha_ingreso: Mapped[DateTime] = mapped_column(
        DateTime, server_default=func.now(), nullable=False
    )

    # Description describing the fault's that the device have or may have
    problema = mapped_column(String(DESCRIPTION_LENGHT), nullable=False)
