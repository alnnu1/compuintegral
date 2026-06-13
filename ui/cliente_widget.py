from PySide6.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QFormLayout
from constants import NAME_LENGHT, PHONE_LENGHT


class ClienteWidget(QWidget):
    def __init__(self):
        super().__init__()

        form_layout = QFormLayout()
        form_layout.setContentsMargins(0, 0, 0, 0)

        self.nombre_widget = QLineEdit()
        self.nombre_widget.setMaxLength(NAME_LENGHT)
        form_layout.addRow("Nombre:", self.nombre_widget)

        self.telefono_widget = QLineEdit()
        # Show the format for phone numbers
        self.telefono_widget.setPlaceholderText("##########")
        self.telefono_widget.setMaxLength(PHONE_LENGHT)
        form_layout.addRow("Numero de celular:", self.telefono_widget)

        self.setLayout(form_layout)

    @property
    def nombre(self):
        return self.nombre_widget.text()

    @property
    def telefono(self):
        return self.telefono_widget.text()
