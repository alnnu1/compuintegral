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
from qasync import asyncSlot

from db.models_qt import ClientesModel, OrdenesModel
from db.session_manager import session_manager
from ui.dialogs import AgregarClienteDialog, AgregarOrdenDialog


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

        # Obtiene todos los clientes despues de crear la tabla
        asyncio.ensure_future(self.clientes_modelo.obtener_clientes())

    def populate_menubar(self):
        agregar_submenu = QMenu("Agregar")
        agregar_submenu.addAction("Cliente", self.dialog_agregar_cliente)
        agregar_submenu.addAction("Orden de servicio", self.dialog_agregar_orden)

        menubar = QMenuBar()
        menubar.addMenu(agregar_submenu)
        menubar.addMenu("Configuración")

        self.setMenuBar(menubar)

    def dialog_agregar_orden(self):
        dlg = AgregarOrdenDialog()
        if dlg.exec() == QDialog.DialogCode.Accepted:
            pass


    @asyncSlot()
    async def dialog_agregar_cliente(self):
        dlg = AgregarClienteDialog()
        if dlg.exec() == QDialog.DialogCode.Accepted:
            nombre, telefono = dlg.cliente_widget.nombre, dlg.cliente_widget.telefono
            await self.clientes_modelo.agregar_cliente(nombre, telefono)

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

    @asyncSlot()
    async def sidebar_menu_changed(self):
        match self.side_menu.currentRow():
            case 0:
                self.table.setModel(self.clientes_modelo)
                await self.clientes_modelo.obtener_clientes()
            case 1:
                self.table.setModel(self.ordenes_modelo)

    def populate_toolbar(self):
        dockwidget = QDockWidget()
        toolbar = QToolBar()
        toolbar.addAction("Agregar", self.dialog_agregar_cliente)
        toolbar.addAction("Modificar")

        toolbar.addSeparator()

        buscar_texto = QLabel()
        buscar_texto.setText("Buscar: ")

        toolbar.addWidget(buscar_texto)

        dockwidget.setWidget(toolbar)
        self.addDockWidget(Qt.TopDockWidgetArea, dockwidget)

    @asyncSlot()
    async def close_app(self):
        await session_manager.close()
