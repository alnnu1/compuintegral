from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, DateTime, func
from db.models.base import Base
from db.models.cliente import Cliente
from db.models.equipo import Equipo
from constants import DESCRIPTION_LENGHT


class Orden(Base):
    """
    Representa una orden de servicio, el cual contiene el equipo y el cliente
    en cuestión, tambien presenta una descripción de la orden y su estado
    presente, ya sea entregado, o en espera.
    """
    __tablename__ = "ordenes"

    def __init__(self):
        pass

    orden_id: Mapped[int] = mapped_column(
        primary_key=True, autoincrement=True)

    cliente_id: Mapped[int] = mapped_column(
        ForeignKey("clientes.cliente_id"))
    cliente: Mapped[Cliente] = relationship()

    equipo_id: Mapped[int] = mapped_column(
        ForeignKey("equipos.equipo_id"))
    equipo: Mapped[Equipo] = relationship()

    # Ver porque user func.now() en lugar de localmente
    fecha_ingreso: Mapped[DateTime] = mapped_column(
        DateTime, server_default=func.now(), nullable=False)

    # Descripcion detallando los detalles erroneos del equipo
    descripcion = mapped_column(String(DESCRIPTION_LENGHT), nullable=False)

    def __repr__(self):
        pass
