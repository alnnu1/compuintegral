from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from db.base import url_object, Base
from db.models.cliente import Cliente
import asyncio


# Approach to create a table and insert a field
async def async_main():
    engine = create_async_engine(url_object)

    # Create tables if they don't exist
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSession(engine) as session:
        async with session.begin():

            # Example of an object
            spongebob = Cliente(
                nombre="spongebob",
                telefono="6182213232",
            )
            session.add(spongebob)

        await session.commit()

    await engine.dispose()


asyncio.run(async_main())
