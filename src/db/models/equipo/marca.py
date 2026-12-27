from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from ..base import Base


class Marca(Base):
    """
    Representa alguna marca de dispositivo, para agregar una capa de
    protección al momento de agregar una marca a un equipo.
    """

    __tablename__ = "marcas"

    marca_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    nombre: Mapped[str] = mapped_column(String(100), unique=True)
