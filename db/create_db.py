from db.models import *

from .session_manager import session_manager


async def create_db():
    async with session_manager.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await session_manager.engine.dispose()
