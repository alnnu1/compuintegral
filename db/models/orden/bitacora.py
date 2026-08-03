from sqlalchemy import DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from constants import DESCRIPTION_LENGHT

from ..base import Base
from ..empleado import Empleado


class Bitacora(Base):
    """
    Representa una entrada de la bitacora de una orden, la cual representa los
    cambios hechos al momento de registro, junto con la fecha de ingreso del registro
    """

    __tablename__ = "bitacoras"

    bitacora_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    orden_id: Mapped[int] = mapped_column(ForeignKey("ordenes.orden_id"))

    empleado_id: Mapped[int] = mapped_column(ForeignKey("empleados.empleado_id"))
    responsable: Mapped[Empleado] = relationship(lazy="joined")

    registro: Mapped[str] = mapped_column(String(DESCRIPTION_LENGHT))

    _fecha_registro: Mapped[DateTime] = mapped_column(
        DateTime, server_default=func.now()
    )

    @property
    def fecha_registro(self):
        return str(self._fecha_registro)
