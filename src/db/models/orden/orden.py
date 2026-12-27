from sqlalchemy import DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates

from constants import DESCRIPTION_LENGHT

from ..base import Base
from ..empleado import Empleado
from ..equipo import Equipo
from .bitacora import Bitacora


class Orden(Base):
    """
    Representa una orden de servicio, el cual contiene el equipo y el cliente
    en cuestión, tambien presenta una descripción de la orden y su estado
    presente, ya sea entregado, o en espera.
    """

    __tablename__ = "ordenes"

    orden_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    empleado_id: Mapped[int] = mapped_column(ForeignKey("empleados.empleado_id"))
    responsable: Mapped[Empleado] = relationship(lazy="joined")

    equipo_id: Mapped[int] = mapped_column(ForeignKey("equipos.equipo_id"))
    equipo: Mapped[Equipo] = relationship(lazy="joined")

    bitacoras: Mapped[list[Bitacora]] = relationship()

    _fecha_ingreso: Mapped[DateTime] = mapped_column(
        DateTime, server_default=func.now()
    )

    @property
    def fecha_ingreso(self):
        # return str(self.fecha_ingreso.strftime("%m/%d/%Y %I:%M %p"))
        return str(self._fecha_ingreso)

    problema: Mapped[str] = mapped_column(String(DESCRIPTION_LENGHT))

    @validates("problema")
    def validate_problema(self, key, problema):
        problema = problema.strip()
        # Este es un ejemplo de validación
        if len(problema) <= 5:
            raise ValueError("Problema o instrucciones muy corta")
        return problema
