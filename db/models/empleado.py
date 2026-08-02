from argon2 import PasswordHasher
from sqlalchemy import Boolean, DateTime, ForeignKey, String, func, select
from sqlalchemy.orm import Mapped, mapped_column, relationship

from constants import NAME_LENGHT, USER_LENGTH

from ..session_manager import session_manager
from .base import Base
from .cliente import Cliente


class Empleado(Base):
    """
    Representa un empleado tanto activo o inactivo, su función es principalmente de
    iniciar sesión dentro del sistema
    """

    __tablename__ = "empleados"

    ph = PasswordHasher()

    empleado_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    cliente_id: Mapped[int] = mapped_column(ForeignKey("clientes.cliente_id"))
    cliente: Mapped[Cliente] = relationship()

    # Usuario para iniciar sesión
    usuario: Mapped[str] = mapped_column(String(USER_LENGTH), unique=True)
    _hash: Mapped[str] = mapped_column(String(255))

    @property
    def password(self):
        return self._hash

    @password.setter
    def password(self, password):
        self._hash = self.ph.hash(password)

    def verify_password(self, password):
        try:
            self.ph.verify(self._hash, password)
            return True
        except Exception:
            return False

        # On success, rehash the password since the verify function exceptions
        # on incorrect password
        if self.ph.check_needs_rehash(self._hash):
            self.password = password

    # Nombre publico que sera mostado en las bitacoras y statusbar, de preferencia
    # debe de ser el nombre corto del empleado
    nombre_publico: Mapped[str] = mapped_column(String(NAME_LENGHT), unique=True)

    es_activo: Mapped[bool] = mapped_column(Boolean, default=True)

    fecha_ingreso: Mapped[DateTime] = mapped_column(DateTime, server_default=func.now())


# Function is in the model itself because it made more sense
async def obtener_empleado_usuario(usuario: str):
    async for session in session_manager.get_session():
        stmt = select(Empleado).where(Empleado.usuario == usuario)
        empleado = await session.scalar(stmt)
    return empleado
