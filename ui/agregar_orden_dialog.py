from db.models.cliente import Cliente
from PySide6.QtWidgets import (
    QDialog,
    QFormLayout,
    QLineEdit,
    QVBoxLayout,
    QDialogButtonBox,
    QGroupBox
)
from ui.cliente_widget import ClienteWidget

class AgregarOrdenDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Agregar Orden de servicio")
        layout = QVBoxLayout(self)

        layout_cliente = QVBoxLayout()
        self.cliente_widget = ClienteWidget()
        layout_cliente.addWidget(self.cliente_widget)

        groupbox_cliente = QGroupBox("Información del cliente")
        groupbox_cliente.setLayout(layout_cliente)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        layout.addWidget(groupbox_cliente)
        layout.addWidget(buttons)

    def accept(self):
        super().accept()

    def obtener_orden(self):
        pass
