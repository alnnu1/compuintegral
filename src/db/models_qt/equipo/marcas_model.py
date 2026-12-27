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

    async def cargar_marcas(self) -> None:
        self.layoutAboutToBeChanged.emit()

        async for session in session_manager.get_session():
            stmt = select(Marca).order_by(Marca.marca_id)
            result = await session.scalars(stmt)
            self.marcas = result.all()

        self.layoutChanged.emit()

    async def crear_marca(self, nombre) -> None:
        self.layoutAboutToBeChanged.emit()
        marca = Marca(nombre=nombre)

        async for session in session_manager.get_session():
            session.add(marca)
            await session.commit()

        self.marcas.append(marca)
        self.layoutChanged.emit()

    def find_index_by_id(self, marca_id):
        for i, marca in enumerate(self.marcas):
            if marca.marca_id == marca_id:
                return i
        return -1
