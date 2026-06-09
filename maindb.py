# Test file for testing the funtionality of the database

from db.models.cliente import Cliente
import asyncio
from faker import Faker
from db.session_manager import session_manager


# Approach to create a table and insert a field
async def async_main():
    # Usar el locale de Mexico
    fake = Faker(locale="es_MX")
    await session_manager.init_db()

    async with session_manager.get_session() as session:
        clientes = []
        for i in range(300):
            # Faker doesnt allow to create phone numbers with specific format
            nombre = fake.name()
            telefono = fake.mexico_fake_phone_number(fake)
            print(telefono)
            clientes.append(Cliente(nombre=nombre,
                                    telefono=telefono))
            session.add_all(clientes)
        await session.commit()

    await session_manager.close()


def mexico_fake_phone_number(faker):
    return f'618{faker.msisdn()[6:]}'


asyncio.run(async_main())
