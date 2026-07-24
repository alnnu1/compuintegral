from PySide6.QtCore import QAbstractListModel, Qt

from db.models import Cliente
from db.models.equipo import Equipo, Marca, TipoDispositivo
from db.session_manager import session_manager


class EquiposModel(QAbstractListModel):
    def __init__(self):
        super().__init__()
        self.equipos = []

    def rowCount(self, parent=None):
        return len(self.equipos)

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None

        equipo: Equipo = self.equipos[index.row()]

        if role == Qt.ItemDataRole.DisplayRole:
            return equipo.nombre_equipo

        return None

    async def crear_equipo(
        self,
        cliente: Cliente,
        tipo_dispositivo: TipoDispositivo,
        marca: Marca,
        descripcion=None,
    ):
        self.layoutAboutToBeChanged.emit()
        # Here goes the validation
        equipo = Equipo(cliente, tipo_dispositivo, marca, descripcion)

        async for session in session_manager.get_session():
            session.add(equipo)
            await session.commit()

        self.equipos.append(equipo)
        self.layoutChanged.emit()
