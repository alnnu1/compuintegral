# Test file for testing the funtionality of the database

from db.models.cliente import Cliente
import asyncio
from db.session_manager import session_manager


# Approach to create a table and insert a field
async def async_main():
    await session_manager.init_db()
    bob = Cliente(nombre="bob espona", telefono="6282334392")
    sandy = Cliente(nombre="sandy", telefono="6282345434")

    print(bob)
    print(sandy)

    async with session_manager.get_session() as session:
        session.add_all([bob, sandy])
        await session.commit()

    await session_manager.close()

asyncio.run(async_main())
