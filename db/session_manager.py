from sqlalchemy import URL
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from constants import HOST, SCHEMA, USER, PASSWORD
from db.models.base import Base

# TODO: Create a __init__.py file to pass the global
# session_manager as import db.session_manager

# Taken from https://dev.to/akarshan/asynchronous-database-sessions-in-fastapi-with-sqlalchemy-1o7e


class SessionManager:

    def __init__(self):
        self.engine: AsyncEngine = None
        self.async_session: async_sessionmaker[AsyncSession] = None

        url_object = URL.create(
            "mariadb+aiomysql",
            username=USER,
            password=PASSWORD,
            host=HOST,
            database=SCHEMA,
        )

        self.engine = create_async_engine(url_object)

        # Create models if they don't exist
        # async with self.engine.begin() as conn:
        #    await conn.run_sync(Base.metadata.create_all)

        # https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html
        self.async_session = async_sessionmaker(self.engine)

    async def close(self):
        if self.engine:
            await self.engine.dispose()

    def get_session(self):
        if self.async_session:
            return self.async_session()


session_manager = SessionManager()
