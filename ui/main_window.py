# Try to seperate as best as possible the main window file
import asyncio
from os.path import abspath

from PySide6.QtCore import QPoint, Qt
from PySide6.QtWidgets import (
    QAbstractItemView,
    QDialog,
    QDockWidget,
    QHeaderView,
    QLabel,
    QListWidget,
    QMainWindow,
    QMenu,
    QMenuBar,
    QStatusBar,
    QTableView,
    QToolBar,
)
from qasync import asyncSlot, asyncWrap

from db.models import Cliente, Empleado, Orden
from db.models_qt import ClientesModel, OrdenesModel
from ui.dialogs import AgregarOrdenDialog, BitacoraDialog, CrearClienteDialog
from utils.print_orden import print_orden


class MainWindow(QMainWindow):
    def __init__(self, empleado: Empleado):
        super().__init__()
        self.showMaximized()

        self.empleado = empleado

        # TODO: Check if the top bar changes in Windows
        self.setDocumentMode(True)

        self.clientes_modelo = ClientesModel()
        self.ordenes_modelo = OrdenesModel()

        self.populate_sidebar()
        self.populate_menubar()
        self.populate_toolbar()
        self.populate_statusbar()

        self.table = QTableView()
        self.table.setModel(self.clientes_modelo)
        self.table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.table.customContextMenuRequested.connect(self.show_context_menu)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableView.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table.setSortingEnabled(True)

        # Resize to make the available space
        horizontal_header = self.table.horizontalHeader()
        horizontal_header.setSectionResizeMode(QHeaderView.ResizeMode.Interactive)
        horizontal_header.setSectionsMovable(True)
        horizontal_header.setSortIndicatorClearable(True)

        vertical_header = self.table.verticalHeader()
        vertical_header.setSortIndicatorClearable(True)

        self.setCentralWidget(self.table)

        # Carga todos los clientes despues de crear la tabla
        asyncio.ensure_future(self.sidebar_menu_changed())

    def populate_menubar(self):
        agregar_submenu = QMenu("Agregar")
        agregar_submenu.addAction("Cliente", self.dialog_crear_cliente)
        agregar_submenu.addAction("Orden de servicio", self.dialog_agregar_orden)

        menubar = QMenuBar()
        menubar.addMenu(agregar_submenu)
        menubar.addMenu("Configuración")

        self.setMenuBar(menubar)

    def populate_sidebar(self):
        dockwidget = QDockWidget()

        self.sidebar_menu = QListWidget()
        self.sidebar_menu.addItem("Clientes")
        self.sidebar_menu.addItem("Ordenes de servicio")

        dockwidget.setAllowedAreas(Qt.LeftDockWidgetArea)
        dockwidget.setWidget(self.sidebar_menu)

        self.addDockWidget(Qt.LeftDockWidgetArea, dockwidget)

        self.sidebar_menu.setCurrentRow(0)
        self.sidebar_menu.currentItemChanged.connect(self.sidebar_menu_changed)

    def populate_toolbar(self):
        dockwidget = QDockWidget()
        toolbar = QToolBar()
        toolbar.addAction("Agregar", self.agregar_boton_clicked)
        toolbar.addAction("Modificar")

        toolbar.addSeparator()

        buscar_texto = QLabel()
        buscar_texto.setText("Buscar: ")

        toolbar.addWidget(buscar_texto)

        dockwidget.setWidget(toolbar)
        self.addDockWidget(Qt.TopDockWidgetArea, dockwidget)

    def populate_statusbar(self):
        statusbar = QStatusBar()

        usuario_label = QLabel(f"Usuario actual: {self.empleado.nombre_publico}")

        statusbar.addPermanentWidget(usuario_label)
        self.setStatusBar(statusbar)

    @asyncSlot()
    async def show_context_menu(self, pos: QPoint):
        index = self.table.indexAt(pos)
        if not index.isValid():
            return

        context_menu = QMenu()

        context_menu.addAction(
            "Agregar Orden de Servicio para este Cliente",
            lambda: self.dialog_agregar_orden_index(index),
        )

        match self.sidebar_menu.currentRow():
            case 0:
                # Necesita ser administrador
                context_menu.addAction("Agregar este Cliente como Empleado")
            case 1:
                context_menu.addAction(
                    "Agregar una Bitacora para esta Orden de Servicio",
                    lambda: self.dialog_agregar_bitacora(index),
                )
                context_menu.addAction(
                    "Imprimir la Orden de Servicio",
                    lambda: self.imprimir_orden_index(index),
                )

        context_menu.exec(self.table.viewport().mapToGlobal(pos))

    @asyncSlot()
    async def dialog_agregar_bitacora(self, index):
        orden = await self.ordenes_modelo.obtener_orden_index(
            index, cargar_bitacoras=True
        )
        dlg = BitacoraDialog(orden, self.empleado)
        await asyncWrap(lambda: dlg.exec())

    @asyncSlot()
    async def imprimir_orden_index(self, index):
        orden = await self.ordenes_modelo.obtener_orden_index(index)
        await self.imprimir_orden(orden)

    async def imprimir_orden(self, orden: Orden):
        template_path = abspath("./templates/plantilla_orden.html")
        await print_orden(self, template_path=template_path, orden=orden)

    @asyncSlot()
    async def dialog_agregar_orden_index(self, index):
        match self.sidebar_menu.currentRow():
            case 0:
                cliente = await self.clientes_modelo.obtener_cliente_index(index)
            case 1:
                cliente = await self.ordenes_modelo.obtener_cliente_index(index)
        await self.dialog_agregar_orden(cliente)

    @asyncSlot()
    async def dialog_agregar_orden(self, cliente_existente: Cliente = None):
        dlg = AgregarOrdenDialog(cliente_existente)
        result = await asyncWrap(lambda: dlg.exec())
        if result == QDialog.DialogCode.Accepted:
            nueva_orden = dlg.obtener_orden()
            await self.ordenes_modelo.agregar_orden(nueva_orden)
            # Not update unless is in the clientes tab
            if self.sidebar_menu.currentRow() == 0:
                await self.clientes_modelo.agregar_cliente(
                    nueva_orden.equipo.propietario
                )
            await self.imprimir_orden(nueva_orden)

    @asyncSlot()
    async def dialog_crear_cliente(self):
        dlg = CrearClienteDialog()
        if dlg.exec() == QDialog.DialogCode.Accepted:
            nuevo_cliente = dlg.obtener_cliente()
            await self.clientes_modelo.agregar_cliente(nuevo_cliente)

    @asyncSlot()
    async def agregar_boton_clicked(self):
        match self.sidebar_menu.currentRow():
            case 0:
                await self.dialog_crear_cliente()
            case 1:
                await self.dialog_agregar_orden()

    @asyncSlot()
    async def sidebar_menu_changed(self):
        self.table.sortByColumn(-1, Qt.DescendingOrder)
        match self.sidebar_menu.currentRow():
            case 0:
                self.table.setModel(self.clientes_modelo)
                await self.clientes_modelo.cargar_clientes()
            case 1:
                self.table.setModel(self.ordenes_modelo)
                await self.ordenes_modelo.cargar_ordenes()
