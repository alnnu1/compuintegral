from PySide6.QtWidgets import QFormLayout, QLineEdit, QWidget

from constants import NAME_LENGHT, PHONE_LENGHT
from db.models import Cliente


class ClienteWidget(QWidget):
    def __init__(self, cliente: Cliente | None = None):
        super().__init__()

        self.cliente = cliente

        form_layout = QFormLayout(self)
        form_layout.setContentsMargins(0, 0, 0, 0)

        if self.cliente:
            id_line = QLineEdit()
            id_line.setReadOnly(True)
            id_line.setText(str(self.cliente.cliente_id))

            form_layout.addRow(self.tr("ID of the Client"), id_line)

        self.nombre_line = QLineEdit()
        self.nombre_line.setMaxLength(NAME_LENGHT)
        form_layout.addRow(self.tr("Name:"), self.nombre_line)

        self.telefono_line = QLineEdit()
        # Show the format for phone numbers
        self.telefono_line.setPlaceholderText("##########")
        self.telefono_line.setMaxLength(PHONE_LENGHT)
        form_layout.addRow(self.tr("Phone Number:"), self.telefono_line)

        if self.cliente:
            self.nombre_line.setText(self.cliente.nombre)
            self.telefono_line.setText(self.cliente.telefono)

        self.setLayout(form_layout)

    def obtener_cliente(self):
        if self.cliente:
            self.cliente.nombre = self.nombre_line.text()
            self.cliente.telefono = self.telefono_line.text()
            return self.cliente

        return Cliente(
            nombre=self.nombre_line.text(), telefono=self.telefono_line.text()
        )
