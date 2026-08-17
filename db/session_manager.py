from ssl import create_default_context

from qasync import asyncSlot
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from utils.db_config import url

# TODO: Create a __init__.py file to pass the global session_manager as import db.session_manager
# Taken from https://dev.to/akarshan/asynchronous-database-sessions-in-fastapi-with-sqlalchemy-1o7e


class SessionManager:
    def __init__(self):
        ssl_context = create_default_context()
        ssl_context.check_hostname = False

        self.async_session: async_sessionmaker[AsyncSession] = None
        self.engine: AsyncEngine = create_async_engine(
            url, connect_args={"ssl": ssl_context}
        )

        # https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html
        # expire_on_commit value in https://github.com/sqlalchemy/sqlalchemy/discussions/11495
        self.session_factory = async_sessionmaker(self.engine, expire_on_commit=False)

    @asyncSlot()
    async def close(self):
        if self.engine:
            await self.engine.dispose()

    async def get_session(self):
        if not self.session_factory:
            raise RuntimeError("Session factory not initialized")

        async with self.session_factory() as session:
            try:
                yield session
            # TODO: Check type of exception
            except Exception as e:
                raise Exception(e)
                await session.rollback()
                # Close local engine because of exception
                await self.close()


session_manager = SessionManager()
