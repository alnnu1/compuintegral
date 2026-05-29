from PySide6.QtCore import QAbstractTableModel, Qt
from db.session_manager import session_manager
from db.models.cliente import Cliente
import asyncio


class ClientesModel(QAbstractTableModel):
    def __init__(self):
        asyncio.ensure_future(self.obtener_clientes())

    def rowCount(self):
        pass

    def columnCount(self):
        pass

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        pass

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):
        pass

    async def obtener_clientes(self):
        await session_manager.init_db()
        async with session_manager() as session:
            self.clientes = session.query(Cliente).all()
            print(self.clientes)
