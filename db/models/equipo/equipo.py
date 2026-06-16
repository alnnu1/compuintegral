from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from db.models.base import Base
from db.models.cliente import Cliente
from constants import DESCRIPTION_LENGHT
from .marca import Marca
from .tipo_dispositivo import TipoDispositivo


class Equipo(Base):
    """
    Representa un equipo electronico perteneciente de un cliente,
    el cual contiene la marca y el tipo de equipo junto con
    la descripcion del equipo (e.g. caracteristicas fisicas)
    """

    __tablename__ = "equipos"

    def __init__(
        self,
        cliente_id: Cliente.cliente_id,
        tipo_dispositivo_id: TipoDispositivo.tipo_dispositivo_id,
        marca_id: Marca.marca_id,
        descripcion: Optional[str] = None,
    ):
        pass

    equipo_id: Mapped[int] = mapped_column(
        primary_key=True, autoincrement=True
    )
    cliente_id: Mapped[int] = mapped_column(ForeignKey("clientes.cliente_id"))

    tipo_dispositivo_id: Mapped[int] = mapped_column(
        ForeignKey("tipos_dispositivo.tipo_dispositivo_id")
    )
    tipo_dispositivo: Mapped[TipoDispositivo] = relationship()

    marca_id: Mapped[int] = mapped_column(ForeignKey("marcas.marca_id"))
    marca: Mapped[Marca] = relationship()

    # Nullable by default, the limit string can be a constant
    descripcion: Mapped[Optional[str]] = mapped_column(
        String(DESCRIPTION_LENGHT)
    )

    def __repr__(self):
        return f"""Equipo(
        equipo_id: {self.equipo_id},
        cliente_id: {self.cliente_id},
        )"""
