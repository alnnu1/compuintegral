from PySide6.QtCore import QAbstractListModel, Qt
from sqlalchemy import select

from db.models.equipo import TipoDispositivo
from db.session_manager import session_manager


class TiposDipositivoModel(QAbstractListModel):
    def __init__(self):
        super().__init__()
        self.tipos_dispositivo = []

    def rowCount(self, parent=None):
        return len(self.tipos_dispositivo)

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None
        tipo_dispositivo = self.tipos_dispositivo[index.row()]

        if role == Qt.ItemDataRole.DisplayRole:
            return tipo_dispositivo.nombre

        return None

    async def obtener_tipos_dispositivo(self):
        async for session in session_manager.get_session():
            stmt = select(TipoDispositivo)
            result = await session.scalars(stmt)
            self.tipos_dispositivo = result.all()
