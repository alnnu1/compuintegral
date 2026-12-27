from PySide6.QtCore import QAbstractListModel, Qt

from db.models.equipo import Equipo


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
            # See if is more convinient to seperate on columns
            if equipo.descripcion:
                return equipo.nombre_equipo + ": " + equipo.descripcion
            else:
                return equipo.nombre_equipo

        return None

    # Is not based in cliente_id because it already queries the list
    def cargar_equipos(self, equipos: list[Equipo]):
        self.layoutAboutToBeChanged.emit()
        self.equipos = equipos
        self.layoutChanged.emit()
