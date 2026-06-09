from PySide6.QtWidgets import (
    QMainWindow,
    QMenuBar,
    QDockWidget,
    QLabel,
    QMenu,
    QToolBar,
    QHeaderView,
    QListWidget,
    QTableView,
)

from PySide6.QtCore import Qt
from db.models_qt.clientes_model import ClientesModel
from ui.agregar_cliente_dialog import AgregarClienteDialog
import asyncio


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.showMaximized()

        self.cliente_modelo = ClientesModel()

        self.populate_sidebar()
        self.populate_menubar()
        self.populate_toolbar()

        tabla = QTableView()
        tabla.setModel(self.cliente_modelo)

        tabla.setAlternatingRowColors(True)
        tabla.setSelectionBehavior(QTableView.SelectionBehavior.SelectRows)
        # Resize to fit the available space
        tabla.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        tabla.setSortingEnabled(True)

        self.setCentralWidget(tabla)

    def populate_menubar(self):
        agregar_submenu = QMenu("Agregar")
        agregar_submenu.addAction(
                "Cliente", self.agregar_cliente)
        agregar_submenu.addAction("Orden de servicio")
        agregar_submenu.addAction("Equipo")

        menubar = QMenuBar()
        menubar.addMenu(agregar_submenu)
        menubar.addMenu("Configuración")

        self.setMenuBar(menubar)

    def agregar_cliente(self):
        dlg = AgregarClienteDialog()
        asyncio.ensure_future(self.wait_up())
        dlg.exec()

    async def wait_up(self):
        await asyncio.sleep(2)
        print(2)

    def populate_sidebar(self):
        dockwidget = QDockWidget()

        side_menu = QListWidget()
        side_menu.addItem("Clientes")
        side_menu.addItem("Ordenes de servicio")

        dockwidget.setAllowedAreas(Qt.LeftDockWidgetArea)
        dockwidget.setWidget(side_menu)

        self.addDockWidget(Qt.LeftDockWidgetArea, dockwidget)

        side_menu.setCurrentRow(0)

        side_menu.currentItemChanged.connect(
            lambda item: asyncio.ensure_future(self.sidebar_menu_changed(item)))

    async def sidebar_menu_changed(self, item):
        await self.cliente_modelo.obtener_clientes()

    def populate_toolbar(self):
        dockwidget = QDockWidget()
        toolbar = QToolBar()
        toolbar.addAction("Agregar")
        toolbar.addAction("Modificar")

        toolbar.addSeparator()

        buscar_texto = QLabel()
        buscar_texto.setText("Buscar: ")

        toolbar.addWidget(buscar_texto)

        dockwidget.setWidget(toolbar)
        self.addDockWidget(Qt.TopDockWidgetArea, dockwidget)
