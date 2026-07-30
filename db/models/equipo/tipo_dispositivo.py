from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from ..base import Base


class TipoDispositivo(Base):
    """
    Representa que tipo de dispositivo es el equipo, (e.g. laptop,
    computadora de escritorio, consola de videojuegos)
    """

    __tablename__ = "tipos_dispositivo"

    tipo_dispositivo_id: Mapped[int] = mapped_column(
        primary_key=True, autoincrement=True
    )

    # Check name length
    nombre: Mapped[str] = mapped_column(String(100), unique=True)
