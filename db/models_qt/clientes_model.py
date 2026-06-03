from PySide6.QtCore import QAbstractTableModel, Qt
from sqlalchemy import select
from db.session_manager import session_manager
from db.models.cliente import Cliente
import qasync


class ClientesModel(QAbstractTableModel):
    def __init__(self):
        super().__init__()
        qasync.run(self.obtener_clientes())
        self.headers = ["Nombre", "Numero de celular"]

    def rowCount(self, parent=None):
        return len(self.clientes)

    def columnCount(self, parent=None):
        return len(self.headers)

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None
        cliente = self.clientes[index.row()]
        col = index.column()
        if role == Qt.ItemDataRole.DisplayRole:
            if col == 0:
                return cliente.nombre
            elif col == 1:
                return cliente.telefono
        return None

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):
        if role == Qt.ItemDataRole.DisplayRole:
            if orientation == Qt.Orientation.Horizontal:
                return self.headers[section]
            else:
                return self.clientes[section].cliente_id
        return None

    async def obtener_clientes(self):
        # Temporal: inizialize session_manager
        await session_manager.init_db()

        async with session_manager.get_session() as session:
            stmt = select(Cliente)
            result = await session.scalars(stmt)
            self.clientes = result.all()

        await session_manager.close()
