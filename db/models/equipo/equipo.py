from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from constants import DESCRIPTION_LENGHT

from ..base import Base
from ..equipo.marca import Marca
from ..equipo.tipo_dispositivo import TipoDispositivo

if TYPE_CHECKING:
    from ..cliente import Cliente


class Equipo(Base):
    """
    Representa un equipo electronico perteneciente de un cliente,
    el cual contiene la marca y el tipo de equipo junto con
    la descripcion del equipo (e.g. caracteristicas fisicas)
    """

    __tablename__ = "equipos"

    equipo_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    cliente_id: Mapped[int] = mapped_column(ForeignKey("clientes.cliente_id"))
    propietario: Mapped[Cliente] = relationship(back_populates="equipos", lazy="joined")

    tipo_dispositivo_id: Mapped[int] = mapped_column(
        ForeignKey("tipos_dispositivo.tipo_dispositivo_id")
    )
    tipo_dispositivo: Mapped[TipoDispositivo] = relationship(lazy="joined")

    marca_id: Mapped[int] = mapped_column(ForeignKey("marcas.marca_id"))
    marca: Mapped[Marca] = relationship(lazy="joined")

    @property
    def nombre_equipo(self):
        """Nombre corto que describe al equipo"""
        return self.marca.nombre + " " + self.tipo_dispositivo.nombre

    # Nullable by default, the maximum length is a constant
    _descripcion: Mapped[str | None] = mapped_column(String(DESCRIPTION_LENGHT))

    @property
    def descripcion(self):
        if not self._descripcion:
            return ""
        return self._descripcion

    @descripcion.setter
    def descripcion(self, descripcion):
        descripcion = descripcion.strip()
        if not descripcion:
            self._descripcion = None
        else:
            self._descripcion = descripcion
