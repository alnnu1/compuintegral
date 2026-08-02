from sqlalchemy import func, select

from constants import (
    DEFAULT_PASSWORD_LOGIN,
    DEFAULT_PHONE_NUMER_LOGIN,
    DEFAULT_PUBLIC_USER,
    DEFAULT_USER_LOGIN,
)
from db.models import *

from .session_manager import session_manager


async def create_db():
    async with session_manager.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await create_default_admin()
    await session_manager.engine.dispose()


async def create_default_admin():
    async for session in session_manager.get_session():
        # Create admin user only if there are no Empleados
        stmt = select(func.count()).select_from(Empleado)
        total_empleados = await session.scalar(stmt)
        if total_empleados == 0:
            admin_cliente = Cliente(
                nombre=DEFAULT_USER_LOGIN, telefono=DEFAULT_PHONE_NUMER_LOGIN
            )
            admin = Empleado(
                cliente=admin_cliente,
                usuario=DEFAULT_USER_LOGIN,
                nombre_publico=DEFAULT_PUBLIC_USER,
                password=DEFAULT_PASSWORD_LOGIN,
            )
            session.add(admin)
            await session.commit()
