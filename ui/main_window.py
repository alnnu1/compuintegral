from PySide6.QtWidgets import (
    QMainWindow,
    QListWidget,
    QListWidgetItem,
    QGridLayout,
    QPushButton,
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.showMaximized()
        self.setGeometry(100, 100, 400, 100)

        layout = QGridLayout(self)
        self.setLayout(layout)

        self.list_widget = QListWidget(self)
        self.list_widget.height = 400
        self.list_widget.addItems(["Learn Python", "Master PyQt"])
        layout.addWidget(self.list_widget, 0, 0, 4, 1)

        # create buttons
        add_button = QPushButton("Add")

        insert_button = QPushButton("Insert")

        remove_button = QPushButton("Remove")

        clear_button = QPushButton("Clear")

        layout.addWidget(add_button, 0, 1)
        layout.addWidget(insert_button, 1, 1)
        layout.addWidget(remove_button, 2, 1)
        layout.addWidget(clear_button, 3, 1)

        # show the window
