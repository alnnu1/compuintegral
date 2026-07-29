from PySide6.QtWidgets import QFormLayout, QLineEdit, QWidget

from constants import NAME_LENGHT, PHONE_LENGHT
from db.models import Cliente


class ClienteWidget(QWidget):
    def __init__(self, cliente: Cliente = None):
        super().__init__()

        form_layout = QFormLayout()
        form_layout.setContentsMargins(0, 0, 0, 0)

        if cliente:
            id_line = QLineEdit()
            id_line.setReadOnly(True)
            id_line.setText(str(cliente.cliente_id))

            form_layout.addRow("ID del Cliente:", id_line)

        self.nombre_line = QLineEdit()
        self.nombre_line.setMaxLength(NAME_LENGHT)
        form_layout.addRow("Nombre:", self.nombre_line)

        self.telefono_line = QLineEdit()
        # Show the format for phone numbers
        self.telefono_line.setPlaceholderText("##########")
        self.telefono_line.setMaxLength(PHONE_LENGHT)
        form_layout.addRow("Numero de celular:", self.telefono_line)

        if cliente:
            self.nombre_line.setText(cliente.nombre)
            self.telefono_line.setText(cliente.telefono)

        self.setLayout(form_layout)

    @property
    def nombre(self):
        return self.nombre_line.text()

    @property
    def telefono(self):
        return self.telefono_line.text()

    def obtener_cliente(self):
        return Cliente(nombre=self.nombre_line.text, telefono=self.telefono_line.text)
