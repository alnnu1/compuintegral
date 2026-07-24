from PySide6.QtCore import QAbstractTableModel, Qt
from sqlalchemy import select

from ..models.cliente import Cliente
from ..session_manager import session_manager


class ClientesModel(QAbstractTableModel):
    def __init__(self):
        super().__init__()
        self.clientes = []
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
                return cliente.telefono_format
        return None

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):
        if role == Qt.ItemDataRole.DisplayRole:
            if orientation == Qt.Orientation.Horizontal:
                return self.headers[section]
            else:
                return self.clientes[section].cliente_id
        return None

    # Obtiene todos los clientes por ahora
    async def obtener_clientes(self):
        self.layoutAboutToBeChanged.emit()
        async for session in session_manager.get_session():
            stmt = select(Cliente)
            result = await session.scalars(stmt)
            self.clientes = result.all()
        self.layoutChanged.emit()

    async def agregar_cliente(self, nombre, telefono):
        cliente = Cliente(nombre, telefono)
        async for session in session_manager.get_session():
            session.add(cliente)
            await session.commit()

        # Temporal: Es solo para obtener todos los clientes y verificar que
        # el cliente fue agregado
        await self.obtener_clientes()
