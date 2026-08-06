from PySide6.QtCore import QAbstractTableModel, Qt
from sqlalchemy import desc, select
from sqlalchemy.orm import joinedload, selectinload

from ..models import Cliente, Orden
from ..session_manager import session_manager


class OrdenesModel(QAbstractTableModel):
    def __init__(self):
        super().__init__()
        self.ordenes = []
        self.headers = [
            self.tr("Responsible"),
            self.tr("Client Name"),
            self.tr("Entry Date"),
            self.tr("Device"),
            self.tr("Order Description"),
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
                    return orden.responsable.nombre_publico
                case 1:
                    return orden.equipo.propietario.nombre
                case 2:
                    return orden.fecha_ingreso
                case 3:
                    return orden.equipo.nombre_equipo
                case 4:
                    return orden.problema

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):
        if role == Qt.ItemDataRole.DisplayRole:
            if orientation == Qt.Orientation.Horizontal:
                return self.headers[section]
            else:
                return self.ordenes[section].orden_id
        return None

    def sort(self, col, order):
        self.layoutAboutToBeChanged.emit()

        match col:
            case -1:
                self.ordenes.sort(key=lambda orden: orden.orden_id, reverse=True)
            case 0:
                self.ordenes.sort(
                    key=lambda orden: orden.responsable.nombre_publico.lower(),
                    reverse=(order == Qt.DescendingOrder),
                )
            case 1:
                self.ordenes.sort(
                    key=lambda orden: orden.equipo.propietario.nombre.lower(),
                    reverse=(order == Qt.DescendingOrder),
                )
            case 2:
                self.ordenes.sort(
                    key=lambda orden: orden.equipo.nombre_equipo.lower(),
                    reverse=(order == Qt.DescendingOrder),
                )
            case 3:
                self.ordenes.sort(
                    key=lambda orden: orden.problema.lower(),
                    reverse=(order == Qt.DescendingOrder),
                )
            case 4:
                self.ordenes.sort(
                    key=lambda orden: orden.fecha_ingreso,
                    reverse=(order == Qt.DescendingOrder),
                )
        self.layoutChanged.emit()

    async def obtener_orden_index(self, index, cargar_bitacoras=False):
        """
        Obtiene la orden indicado por el index, actualiza la orden
        en caso de algun cambio
        """
        if not index.isValid():
            return None

        orden_id = self.ordenes[index.row()].orden_id

        async for session in session_manager.get_session():
            stmt = select(Orden).where(Orden.orden_id == orden_id)
            if cargar_bitacoras:
                stmt = stmt.options(selectinload(Orden.bitacoras))
            result = await session.scalars(stmt)
            orden = result.first()

        return orden

    async def obtener_cliente_index(self, index):
        """
        Obtiene el cliente indicado por el index, actualiza el modelo
        de cliente al momento de retrivir
        """
        if not index.isValid():
            return None

        cliente_id = self.ordenes[index.row()].equipo.propietario.cliente_id

        async for session in session_manager.get_session():
            stmt = (
                select(Cliente)
                .where(Cliente.cliente_id == cliente_id)
                .options(joinedload(Cliente.equipos))
            )
            result = await session.scalars(stmt)
            cliente = result.first()

        return cliente

    async def cargar_ordenes(self) -> None:
        self.layoutAboutToBeChanged.emit()

        async for session in session_manager.get_session():
            # Lazy loading only works when there is an active session running, in this
            # case is better to use eager loading (joined) to load everything we need
            stmt = (
                select(Orden)
                .options(selectinload(Orden.responsable))
                .order_by(desc(Orden.orden_id))
            )
            result = await session.scalars(stmt)
            self.ordenes = result.all()

        self.layoutChanged.emit()

    async def agregar_orden(self, orden) -> Orden:
        self.layoutAboutToBeChanged.emit()

        async for session in session_manager.get_session():
            session.add(orden)
            await session.commit()
            await session.refresh(orden)

        await self.cargar_ordenes()
        self.layoutChanged.emit()
