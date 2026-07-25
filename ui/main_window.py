# Try to seperate as best as possible the main window file
import asyncio

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QDockWidget,
    QHeaderView,
    QLabel,
    QListWidget,
    QMainWindow,
    QMenu,
    QMenuBar,
    QTableView,
    QToolBar,
)
from qasync import asyncSlot, asyncWrap

from db.models_qt import ClientesModel, OrdenesModel
from db.session_manager import session_manager
from ui.dialogs import AgregarOrdenDialog, CrearClienteDialog


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.showMaximized()

        self.clientes_modelo = ClientesModel()
        self.ordenes_modelo = OrdenesModel()

        self.populate_sidebar()
        self.populate_menubar()
        self.populate_toolbar()

        self.table = QTableView()
        self.table.setModel(self.clientes_modelo)

        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableView.SelectionBehavior.SelectRows)
        # Resize to fit the available space
        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.table.setSortingEnabled(True)
        self.setCentralWidget(self.table)

        # Carga todos los clientes despues de crear la tabla
        asyncio.ensure_future(self.clientes_modelo.cargar_clientes())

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

        self.side_menu = QListWidget()
        self.side_menu.addItem("Clientes")
        self.side_menu.addItem("Ordenes de servicio")

        dockwidget.setAllowedAreas(Qt.LeftDockWidgetArea)
        dockwidget.setWidget(self.side_menu)

        self.addDockWidget(Qt.LeftDockWidgetArea, dockwidget)

        self.side_menu.setCurrentRow(0)
        self.side_menu.currentItemChanged.connect(self.sidebar_menu_changed)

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

    @asyncSlot()
    async def dialog_agregar_orden(self):
        dlg = AgregarOrdenDialog()
        result = await asyncWrap(lambda: dlg.exec())
        if result == QDialog.DialogCode.Accepted:
            nueva_orden = dlg.obtener_orden()
            await self.ordenes_modelo.agregar_orden(nueva_orden)

    @asyncSlot()
    async def dialog_crear_cliente(self):
        dlg = CrearClienteDialog()
        if dlg.exec() == QDialog.DialogCode.Accepted:
            nuevo_cliente = dlg.obtener_cliente()
            await self.clientes_modelo.agregar_cliente(nuevo_cliente)

    @asyncSlot()
    async def agregar_boton_clicked(self):
        match self.side_menu.currentRow():
            case 0:
                await self.dialog_crear_cliente()
            case 1:
                await self.dialog_agregar_orden()

    @asyncSlot()
    async def sidebar_menu_changed(self):
        match self.side_menu.currentRow():
            case 0:
                self.table.setModel(self.clientes_modelo)
                await self.clientes_modelo.cargar_clientes()
            case 1:
                self.table.setModel(self.ordenes_modelo)
                await self.ordenes_modelo.cargar_ordenes()

    @asyncSlot()
    async def close_app(self):
        await session_manager.close()
