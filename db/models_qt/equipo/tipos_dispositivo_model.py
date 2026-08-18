from PySide6.QtCore import QAbstractListModel, Qt
from sqlalchemy import select

from ...models.equipo import TipoDispositivo
from ...session_manager import session_manager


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

    async def cargar_tipos_dispositivo(self) -> None:
        self.layoutAboutToBeChanged.emit()

        async for session in session_manager.get_session():
            stmt = select(TipoDispositivo).order_by(TipoDispositivo.tipo_dispositivo_id)
            result = await session.scalars(stmt)
            self.tipos_dispositivo = result.all()

        self.layoutChanged.emit()

    async def crear_tipo_dispositivo(self, nombre) -> None:
        self.layoutAboutToBeChanged.emit()
        tipo_dispositivo = TipoDispositivo(nombre=nombre)

        async for session in session_manager.get_session():
            session.add(tipo_dispositivo)
            await session.commit()

        self.tipos_dispositivo.append(tipo_dispositivo)
        self.layoutChanged.emit()

    def find_index_by_id(self, tipo_dispositivo_id):
        for i, tipo_dispositivo in enumerate(self.tipos_dispositivo):
            if tipo_dispositivo.tipo_dispositivo_id == tipo_dispositivo_id:
                return i
        return -1
