from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from ..base import Base


class TipoDispositivo(Base):
    """
    Representa que tipo de dispositivo es el equipo, (e.g. laptop,
    computadora de escritorio, consola de videojuegos)
    """

    __tablename__ = "tipos_dispositivo"

    def __init__(self, nombre: String):
        self.nombre = nombre

    tipo_dispositivo_id: Mapped[int] = mapped_column(
        primary_key=True, autoincrement=True
    )

    nombre = mapped_column(String(100), unique=True, nullable=False)

    def __repr__(self):
        return f"""TipoDispositivo(
        tipo_dispositivo_id={self.tipo_dispositivo_id}, 
        nombre={self.nombre})
        """
