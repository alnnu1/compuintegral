from PySide6.QtCore import QAbstractTableModel, Qt


class OrdenesModel(QAbstractTableModel):
    def __init__(self, parent):
        super().__init__()
        self.ordenes = []
        self.headers = [
            "Nombre del cliente",
            "Equipo",
            "Descripción del problema",
            "Estatus",
        ]

    def rowCount(self, parent=None):
        return len(self.ordenes)

    def columnCount(self, parent=None):
        return len(self.headers)

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):
        if role == Qt.ItemDataRole.DisplayRole:
            if orientation == Qt.Orientation.Horizontal:
                return self.headers[section]
            else:
                return self.ordenes[section].orden_id
        return None
