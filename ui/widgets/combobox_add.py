from PySide6.QtWidgets import QComboBox, QHBoxLayout, QPushButton, QWidget


class ComboBoxAddButton(QWidget):
    def __init__(self):
        super().__init__()

        horizontal_layout = QHBoxLayout()
        horizontal_layout.setContentsMargins(0, 0, 0, 0)

        self.combobox = QComboBox()

        # Consider using another text for the add button
        # Consider custom QDialog for the dialog pop-up
        self.add_button = QPushButton("Agregar...")
        self.add_button.setToolTip("Agregar un nuevo registro")

        horizontal_layout.addWidget(self.combobox, stretch=1)
        horizontal_layout.addWidget(self.add_button)

        self.setLayout(horizontal_layout)
