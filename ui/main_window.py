from PySide6.QtWidgets import (
    QMainWindow,
    QMenuBar,
    QDockWidget,
    QMenu,
    QListWidget,
    QTableView,
)

from PySide6.QtCore import Qt


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.showMaximized()

        agregar_submenu = QMenu("Agregar")
        agregar_submenu.addAction("Cliente")
        agregar_submenu.addAction("Orden de servicio")
        agregar_submenu.addAction("Equipo")

        menubar = QMenuBar()
        menubar.addMenu(agregar_submenu)
        menubar.addMenu("Configuración")

        self.setMenuBar(menubar)

        side_menu = QListWidget()
        side_menu.addItem("Clientes")
        side_menu.addItem("Ordenes de servicio")

        dockwidget = QDockWidget()

        dockwidget.setAllowedAreas(Qt.LeftDockWidgetArea)
        dockwidget.setWidget(side_menu)

        self.addDockWidget(Qt.LeftDockWidgetArea, dockwidget)

        # Temporal
        tabla = QTableView()
        self.setCentralWidget(tabla)
