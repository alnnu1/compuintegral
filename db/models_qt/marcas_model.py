# It's the same functions for the TiposDispositivoModel
from PySide6.QtCore import QAbstractListModel, Qt
from sqlalchemy import select

from db.models.equipo import Marca
from db.session_manager import session_manager


class MarcasModel(QAbstractListModel):
    def __init__(self):
        super().__init__()
        self.marcas = []

    def rowCount(self, parent=None):
        return len(self.marcas)

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None
        marca = self.marcas[index.row()]

        if role == Qt.ItemDataRole.DisplayRole:
            return marca.nombre

        return None

    async def obtener_marcas(self):
        async for session in session_manager.get_session():
            stmt = select(Marca)
            result = await session.scalars(stmt)
            self.marcas = result.all()
