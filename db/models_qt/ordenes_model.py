from PySide6.QtCore import QAbstractTableModel, Qt

from ..models import Orden


class OrdenesModel(QAbstractTableModel):
    def __init__(self):
        super().__init__()
        self.ordenes = []
        self.headers = [
            "Nombre del cliente",
            "Equipo",
            "Descripción del problema",
            "Fecha de ingreso",
            "Estatus",
        ]

    def rowCount(self, parent=None):
        return len(self.ordenes)

    def columnCount(self, parent=None):
        return len(self.headers)

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None
        orden: Orden = self.ordenes[index.row()]
        col = index.column()
        if role == Qt.ItemDataRole.DisplayRole:
            match col:
                case 0:
                    return orden.equipo.propietario.nombre
                case 1:
                    return orden.equipo.nombre_equipo
                case 2:
                    return orden.problema
                case 3:
                    return orden.fecha_ingreso
                case 4:
                    return "Pendiente"

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):
        if role == Qt.ItemDataRole.DisplayRole:
            if orientation == Qt.Orientation.Horizontal:
                return self.headers[section]
            else:
                return self.ordenes[section].orden_id
        return None
