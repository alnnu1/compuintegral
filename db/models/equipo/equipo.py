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
        cliente: Cliente,
        tipo_dispositivo: TipoDispositivo,
        marca: Marca,
        descripcion=None,
    ):
        self.propietario = cliente
        self.tipo_dispositivo = tipo_dispositivo
        self.marca = marca
        self.descripcion = descripcion

    equipo_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    cliente_id: Mapped[int] = mapped_column(ForeignKey("clientes.cliente_id"))
    propietario: Mapped[Cliente] = relationship(back_populates="equipos")

    tipo_dispositivo_id: Mapped[int] = mapped_column(
        ForeignKey("tipos_dispositivo.tipo_dispositivo_id")
    )
    tipo_dispositivo: Mapped[TipoDispositivo] = relationship()

    marca_id: Mapped[int] = mapped_column(ForeignKey("marcas.marca_id"))
    marca: Mapped[Marca] = relationship()

    @property
    def nombre_equipo(self):
        """Nombre corto que describe al equipo"""
        return self.marca.nombre + " " + self.tipo_dispositivo.nombre

    # Nullable by default, the maximum length is a constant
    descripcion: Mapped[Optional[str]] = mapped_column(String(DESCRIPTION_LENGHT))

    def __repr__(self):
        return f"""
        Equipo(
            equipo_id: {self.equipo_id},
            cliente_id: {self.cliente_id},
            tipos_dispositivo: {self.tipo_dispositivo.nombre},
            marca: {self.marca.nombre},
            descripcion: {self.descripcion})
        """
