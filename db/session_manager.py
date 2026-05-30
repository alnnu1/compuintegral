from sqlalchemy import URL
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from constraints import host, schema, user, password
from db.models.base import Base

# TODO: Create a __init__.py file to pass the global
# session_manager as import db.session_manager

# Taken from https://dev.to/akarshan/asynchronous-database-sessions-in-fastapi-with-sqlalchemy-1o7e
class SessionManager:

    def __init__(self):
        self.engine: AsyncEngine = None
        self.async_session: async_sessionmaker[AsyncSession] = None

    async def init_db(self):
        url_object = URL.create(
            "mariadb+aiomysql",
            username=user,
            password=password,
            host=host,
            database=schema,
        )

        self.engine = create_async_engine(url_object)

        # drop and create tables
        async with self.engine.begin() as conn:
            #await conn.run_sync(Base.metadata.drop_all)
            await conn.run_sync(Base.metadata.create_all)

        # https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html
        self.async_session = async_sessionmaker(self.engine)

    async def close(self):
        if self.engine:
            await self.engine.dispose()

    def get_session(self):
        if self.async_session:
            return self.async_session()


session_manager = SessionManager()
