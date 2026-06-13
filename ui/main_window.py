from PySide6.QtWidgets import (
    QMainWindow,
    QMenuBar,
    QDockWidget,
    QLabel,
    QDialog,
    QMenu,
    QToolBar,
    QHeaderView,
    QListWidget,
    QTableView,
)

from PySide6.QtCore import Qt
from db.models_qt.clientes_model import ClientesModel
from ui.agregar_cliente_dialog import AgregarClienteDialog
from ui.agregar_orden_dialog import AgregarOrdenDialog
import asyncio
from db.session_manager import session_manager
from qasync import asyncSlot


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.showMaximized()

        self.cliente_modelo = ClientesModel()

        self.populate_sidebar()
        self.populate_menubar()
        self.populate_toolbar()

        table = QTableView()
        table.setModel(self.cliente_modelo)

        table.setAlternatingRowColors(True)
        table.setSelectionBehavior(QTableView.SelectionBehavior.SelectRows)
        # Resize to fit the available space
        table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        table.setSortingEnabled(True)
        self.setCentralWidget(table)

        # Obtiene todos los clientes despues de crear la tabla
        asyncio.ensure_future(self.cliente_modelo.obtener_clientes())

    def populate_menubar(self):
        agregar_submenu = QMenu("Agregar")
        agregar_submenu.addAction(
            "Cliente", self.dialog_agregar_cliente)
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
            cliente = dlg.obtener_cliente()
            await self.cliente_modelo.agregar_cliente(cliente)

    def populate_sidebar(self):
        dockwidget = QDockWidget()

        side_menu = QListWidget()
        side_menu.addItem("Clientes")
        side_menu.addItem("Ordenes de servicio")

        dockwidget.setAllowedAreas(Qt.LeftDockWidgetArea)
        dockwidget.setWidget(side_menu)

        self.addDockWidget(Qt.LeftDockWidgetArea, dockwidget)

        side_menu.setCurrentRow(0)
        side_menu.currentItemChanged.connect(self.sidebar_menu_changed)

    @asyncSlot()
    async def sidebar_menu_changed(self):
        await self.cliente_modelo.obtener_clientes()

    def populate_toolbar(self):
        dockwidget = QDockWidget()
        toolbar = QToolBar()
        toolbar.addAction("Agregar",
                          self.dialog_agregar_cliente)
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
