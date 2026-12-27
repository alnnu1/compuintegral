from PySide6.QtCore import QAbstractTableModel, Qt
from PySide6.QtGui import QBrush, QColor, QGuiApplication
from sqlalchemy import desc, select

from ..models import Empleado
from ..session_manager import session_manager


class EmpleadosModel(QAbstractTableModel):
    def __init__(self):
        super().__init__()
        self.empleados = []
        self.headers = [
            self.tr("Register Date"),
            self.tr("Public Name"),
            self.tr("Username"),
            self.tr("Is Active"),
        ]

    def rowCount(self, parent=None):
        return len(self.empleados)

    def columnCount(self, parent=None):
        return len(self.headers)

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None
        empleado = self.empleados[index.row()]
        col = index.column()
        if role == Qt.ItemDataRole.DisplayRole:
            match col:
                case 0:
                    return empleado.fecha_ingreso
                case 1:
                    return empleado.nombre_publico
                case 2:
                    return empleado.usuario
                case 3:
                    # Was trying to use lambda
                    if empleado.es_activo:
                        return self.tr("Yes")
                    else:
                        return self.tr("No")
                case _:
                    return None
        elif role == Qt.ItemDataRole.BackgroundRole and col == 3:
            # TODO: Check if QGuiApplication.styleHints().colorScheme() changes
            # otherwise use darkdetect or a palette
            scheme = QGuiApplication.styleHints().colorScheme()
            if empleado.es_activo:
                if scheme in (Qt.ColorScheme.Light, Qt.ColorScheme.Unknown):
                    return QBrush(QColor("lightgreen"))
                else:
                    return QBrush(QColor("darkgreen"))
            else:
                if scheme in (Qt.ColorScheme.Light, Qt.ColorScheme.Unknown):
                    return QBrush(QColor("lightred"))
                else:
                    return QBrush(QColor("darkred"))

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):
        if role == Qt.ItemDataRole.DisplayRole:
            if orientation == Qt.Orientation.Horizontal:
                return self.headers[section]
            else:
                return self.empleados[section].empleado_id
        return None

    def sort(self, col, order):
        self.layoutAboutToBeChanged.emit()
        match col:
            case -1:
                self.empleados.sort(
                    key=lambda empleado: empleado.empleado_id, reverse=True
                )
            case 0:
                self.empleados.sort(
                    key=lambda empleado: empleado.fecha_ingreso,
                    reverse=(order == Qt.DescendingOrder),
                )
            case 1:
                self.empleados.sort(
                    key=lambda empleado: empleado.nombre_publico.lower(),
                    reverse=(order == Qt.DescendingOrder),
                )
            case 2:
                self.empleados.sort(
                    key=lambda empleado: empleado.usuario.lower(),
                    reverse=(order == Qt.DescendingOrder),
                )
        self.layoutChanged.emit()

    async def obtener_empleado_index(self, index):
        if not index.isValid():
            return None

        empleado_id = self.empleado[index.row()].empleado_id

        async for session in session_manager.get_session():
            stmt = select.get(Empleado, empleado_id)
            empleado = await session.scalar(stmt)

        return empleado

    async def cargar_emplados(self) -> None:
        self.layoutAboutToBeChanged.emit()
        async for session in session_manager.get_session():
            stmt = select(Empleado).order_by(desc(Empleado.empleado_id))
            result = await session.scalars(stmt)
            self.empleados = result.all()
        self.layoutChanged.emit()

    async def agregar_empleado(self, empleado: Empleado) -> None:
        self.layoutAboutToBeChanged.emit()
        async for session in session_manager.get_session():
            session.add(empleado)
            await session.commit()

        await self.cargar_emplados()
        self.layoutChanged.emit()
