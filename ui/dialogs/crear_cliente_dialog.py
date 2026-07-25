from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QVBoxLayout,
)

from db.models import Cliente
from ui.widgets.cliente_widget import ClienteWidget


class CrearClienteDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Agregar cliente")
        layout = QVBoxLayout(self)

        self.cliente_widget = ClienteWidget()
        layout.addWidget(self.cliente_widget)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        layout.addWidget(buttons)

    def accept(self):
        super().accept()

    def obtener_cliente(self):
        return Cliente(
            nombre=self.cliente_widget.nombre, telefono=self.cliente_widget.telefono
        )
