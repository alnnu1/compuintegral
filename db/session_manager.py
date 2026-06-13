from sqlalchemy import URL
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from constants import HOST, PORT, SCHEMA, USER, PASSWORD

# TODO: Create a __init__.py file to pass the global
# session_manager as import db.session_manager
# Taken from https://dev.to/akarshan/asynchronous-database-sessions-in-fastapi-with-sqlalchemy-1o7e


class SessionManager:
    def __init__(self):
        self.engine: AsyncEngine = None
        self.async_session: async_sessionmaker[AsyncSession] = None

        # Temporal: Only using the credentials from constants.py
        url_object = URL.create(
            "mariadb+aiomysql",
            username=USER,
            port=PORT,
            password=PASSWORD,
            host=HOST,
            database=SCHEMA,
        )

        self.engine = create_async_engine(url_object)

        # https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html
        self.session_factory = async_sessionmaker(self.engine)

    async def close(self):
        if self.engine:
            await self.engine.dispose()

    async def get_session(self):
        if not self.session_factory:
            raise RuntimeError("Session factory not initialized")

        async with self.session_factory() as session:
            try:
                yield session
            except Exception as e:
                raise Exception(e)
                await session.rollback()
                # Close local engine because of exception
                await self.close()


session_manager = SessionManager()
