# Test file for testing the funtionality of the database
from db.models.cliente import Cliente
import db.models.equipo
from db.models.orden import Orden
import asyncio
from faker import Faker
from db.session_manager import session_manager
from db.models.base import Base

# Approach to create a table and insert a field


async def async_main():
    # Usar el locale de Mexico
    fake = Faker(locale="es_MX")

    async with session_manager.engine.begin() as conn:
        #        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    async for session in session_manager.get_session():
        clientes = []
        for i in range(300):
            # Faker doesnt allow to create phone numbers with specific format
            nombre = fake.name()
            telefono = mexico_fake_phone_number(fake)
            clientes.append(Cliente(nombre=nombre,
                                telefono=telefono))
        session.add_all(clientes)
        await session.commit()

    await session_manager.close()


def mexico_fake_phone_number(faker):
    return f'618{faker.msisdn()[6:]}'


asyncio.run(async_main())
