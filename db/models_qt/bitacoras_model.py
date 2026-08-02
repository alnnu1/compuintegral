from PySide6.QtCore import QAbstractTableModel, Qt

from ..models.orden import Bitacora
from ..session_manager import session_manager


class BitacorasModel(QAbstractTableModel):
    def __init__(self):
        super().__init__()
        self.bitacoras = []
        self.headers = ["Responsable", "Fecha de registro", "Registro"]

    def rowCount(self, parent=None):
        return len(self.bitacoras)

    def columnCount(self, parent=None):
        return len(self.headers)

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None

        bitacora = self.bitacoras[index.row()]
        col = index.column()

        if role == Qt.ItemDataRole.DisplayRole:
            match col:
                case 0:
                    return bitacora.fecha_ingreso
                case 1:
                    return bitacora.propietario.nombre_publico
                case 3:
                    return bitacora.registro

        return None

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):
        if (
            role == Qt.ItemDataRole.DisplayRole
            and orientation == Qt.Orientation.Horizontal
        ):
            return self.headers[section]
        return None

    def sort(self, col, order):
        self.layoutAboutToBeChanged.emit()
        self.layoutChanged.emit()

    def cargar_bitacora(self, bitacoras: list[Bitacora]) -> None:
        self.layoutAboutToBeChanged.emit()
        self.bitacoras = bitacoras
        self.layoutChanged.emit()

    async def agregar_bitacora(self, bitacora: Bitacora) -> None:
        self.layoutAboutToBeChanged.emit()
        async for session in session_manager.get_session():
            session.add(bitacora)
            await session.commit()

        await self.bitacoras.append(bitacora)
        self.layoutChanged.emit()
