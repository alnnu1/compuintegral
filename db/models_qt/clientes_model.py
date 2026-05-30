from PySide6.QtCore import QAbstractTableModel, Qt
from sqlalchemy import select
from db.session_manager import session_manager
from db.models.cliente import Cliente
import asyncio


class ClientesModel(QAbstractTableModel):
    def __init__(self):
        # This creates its own thread for asyncio
        asyncio.ensure_future(self.obtener_clientes())

    def rowCount(self):
        return len(self.clientes)

    def columnCount(self):
        pass

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        pass

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):
        pass

    async def obtener_clientes(self):

        # Temporal: inizialize session_manager
        await session_manager.init_db()

        await asyncio.sleep(10)
        async with session_manager.get_session() as session:
            stmt = select(Cliente)
            result = await session.scalars(stmt)
            self.clientes = result.all()

            print(self.clientes)

        await session_manager.close()
