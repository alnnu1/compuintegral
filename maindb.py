# Test file for testing the funtionality of the database

from db.models.cliente import Cliente
import asyncio
from db.session_manager import session_manager


# Approach to create a table and insert a field
async def async_main():
    await session_manager.init_db()
    bob = Cliente(nombre="bob espona", telefono="6282334392")
    print(bob)

    async with session_manager.get_session() as session:
        session.add(bob)
        await session.commit()

    await session_manager.close()

asyncio.run(async_main())
