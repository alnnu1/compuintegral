from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from db.session_manager import session_manager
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

    async def agregar_tipo_dispositivo(self, nombre):
        tipo_dispositivo = TipoDispositivo(nombre)

        async for session in session_manager.get_session():
            session.add(tipo_dispositivo)
            await session.commit()

        return tipo_dispositivo

    def __repr__(self):
        return f"TipoDispositivo(tipo_dispositivo_id={self.tipo_dispositivo_id}, nombre={self.nombre})"
