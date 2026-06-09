from PySide6.QtWidgets import QDialog, QFormLayout, QLineEdit, QVBoxLayout
from constants import NAME_LENGHT, PHONE_LENGHT


class AgregarClienteDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Agregar cliente")

        layout = QVBoxLayout(self)
        form_layout = QFormLayout()

        self.nombre = QLineEdit()
        self.nombre.setMaxLength(NAME_LENGHT)
        form_layout.addRow("Nombre:", self.nombre)

        self.telefono = QLineEdit()
        self.telefono.setMaxLength(PHONE_LENGHT)
        form_layout.addRow("Numero de celular:", self.telefono)

        layout.addLayout(form_layout)
