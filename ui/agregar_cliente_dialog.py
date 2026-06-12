from db.models.cliente import Cliente
from PySide6.QtWidgets import (
    QDialog, QFormLayout, QLineEdit, QVBoxLayout, QDialogButtonBox)
from constants import NAME_LENGHT, PHONE_LENGHT
import phonenumbers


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
        # Show the format for phone numbers
        self.telefono.setPlaceholderText('##########')
        self.telefono.setMaxLength(PHONE_LENGHT)
        form_layout.addRow("Numero de celular:", self.telefono)

        layout.addLayout(form_layout)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        layout.addWidget(buttons)

    def accept(self):
        super().accept()

    def obtener_cliente(self):
        cliente = Cliente(
            nombre=self.nombre.text(),
            telefono=self.telefono.text()
        )
        return cliente
