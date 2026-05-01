from sqlalchemy import URL
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from constraints import schema, host

# https://docs.sqlalchemy.org/en/13/orm/extensions/declarative/basic_use.html
Base = declarative_base()

async def start_db(nombre, password):
    url_object = URL.create(
        "mariadb+aiomysql",
        username=nombre,
        password=password,
        host=host,
        database=schema,
    )

    # self to not dispose the engine
    engine = create_async_engine(url_object)

    # drop and create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    # https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html
    self.async_session = async_sessionmaker(engine)

    await engine.dispose()
