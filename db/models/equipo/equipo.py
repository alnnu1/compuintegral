from typing import TYPE_CHECKING, Optional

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

    def __init__(
        self,
        tipo_dispositivo: TipoDispositivo,
        marca: Marca,
        descripcion: str = None,
        propietario: Cliente = None,
    ):
        self.tipo_dispositivo = tipo_dispositivo
        self.marca = marca
        self.descripcion = descripcion
        self.propietario = propietario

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
    descripcion: Mapped[Optional[str]] = mapped_column(String(DESCRIPTION_LENGHT))
