# Test file for testing the database

from db.base import start_db
from db.models.cliente import Cliente
import asyncio


# Approach to create a table and insert a field
async def async_main():
    async with Session as session:
        # Example of an object
        spongebob = Cliente(
            nombre="spongebob",
            telefono="6182213232",
        )
        session.add(spongebob)
        await session.commit()


asyncio.run(start_db("aln", "aln"))
