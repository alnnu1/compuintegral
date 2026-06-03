# Test file for testing the funtionality of the database

from db.models.cliente import Cliente
import asyncio
from faker import Faker
from db.session_manager import session_manager


# Approach to create a table and insert a field
async def async_main():
    fake = Faker()
    await session_manager.init_db()

    async with session_manager.get_session() as session:
        clientes = []
        for i in range(200):
            clientes.append(Cliente(nombre=fake.name(),
                              telefono=fake.numerify(text='##########')))
            session.add_all(clientes)
        await session.commit()

    await session_manager.close()

asyncio.run(async_main())
