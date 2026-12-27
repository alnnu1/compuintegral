from PySide6.QtCore import QAbstractTableModel, Qt
from sqlalchemy import desc, select
from sqlalchemy.orm import joinedload

from ..models.cliente import Cliente
from ..session_manager import session_manager


class ClientesModel(QAbstractTableModel):
    def __init__(self):
        super().__init__()
        self.clientes = []
        self.headers = [self.tr("Name"), self.tr("Phone Number")]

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

    def sort(self, col, order):
        self.layoutAboutToBeChanged.emit()
        if col == -1:
            self.clientes.sort(key=lambda cliente: cliente.cliente_id, reverse=True)
        if col == 0:
            self.clientes.sort(
                key=lambda cliente: cliente.nombre.lower(),
                reverse=(order == Qt.DescendingOrder),
            )
        self.layoutChanged.emit()

    async def obtener_cliente_index(self, index):
        """
        Obtiene el cliente indicado por el index, actualiza el modelo
        de cliente al momento de retrivir
        """
        if not index.isValid():
            return None

        cliente_id = self.clientes[index.row()].cliente_id

        async for session in session_manager.get_session():
            stmt = (
                select(Cliente)
                .where(Cliente.cliente_id == cliente_id)
                .options(joinedload(Cliente.equipos))
            )
            result = await session.scalars(stmt)
            cliente = result.first()

        return cliente

    async def cargar_clientes(self) -> None:
        self.layoutAboutToBeChanged.emit()
        async for session in session_manager.get_session():
            stmt = select(Cliente).order_by(desc(Cliente.cliente_id))
            result = await session.scalars(stmt)
            self.clientes = result.all()
        self.layoutChanged.emit()

    async def agregar_cliente(self, cliente: Cliente) -> None:
        self.layoutAboutToBeChanged.emit()
        async for session in session_manager.get_session():
            session.add(cliente)
            await session.commit()

        await self.cargar_clientes()
        self.layoutChanged.emit()
