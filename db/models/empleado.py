from sqlalchemy import Boolean, DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column

from constants import USER_LENGTH

from .base import Base


class Empleado(Base):
    """
    Representa un empleado tanto activo o inactivo, su función es principalmente de
    iniciar sesión dentro del sistema
    """

    __tablename__ = "empleados"

    empleado_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    cliente_id: Mapped[int] = mapped_column(ForeignKey("clientes.cliente_id"))

    usuario = mapped_column(String(USER_LENGTH), unique=True, nullable=False)
    nombre_publico = mapped_column(String(USER_LENGTH), unique=True, nullable=False)

    password_hash = mapped_column(String(255), nullable=False)

    es_activo: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    fecha_ingreso: Mapped[DateTime] = mapped_column(
        DateTime, server_default=func.now(), nullable=False
    )
