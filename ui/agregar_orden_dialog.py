from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QLineEdit,
    QComboBox,
    QFormLayout,
    QVBoxLayout,
    QGridLayout,
    QTextEdit,
    QDialogButtonBox,
    QGroupBox,
)
from ui.cliente_widget import ClienteWidget
from db.models_qt.tipos_dispositivo_model import TiposDipositivoModel
from db.models_qt.marcas_model import MarcasModel
import asyncio


class AgregarOrdenDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Agregar orden de servicio")
        layout = QVBoxLayout(self)

        self.populate_cliente()
        self.populate_equipo()

        layout_orden = QFormLayout()
        groupbox_orden = QGroupBox("Orden de servicio")

        orden_descripcion_text = QTextEdit()
        layout_orden.addRow("Descripción:", orden_descripcion_text)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        groupbox_orden.setLayout(layout_orden)

        layout.addWidget(self.groupbox_cliente)
        layout.addWidget(self.groupbox_equipo)
        layout.addWidget(groupbox_orden)
        layout.addWidget(buttons)

    def populate_cliente(self):
        self.cliente_widget = ClienteWidget()

        layout_cliente = QVBoxLayout()
        layout_cliente.addWidget(self.cliente_widget)

        self.groupbox_cliente = QGroupBox("Información del cliente")
        self.groupbox_cliente.setLayout(layout_cliente)

    def populate_equipo(self):
        layout_equipo = QFormLayout()

        tipo_dispositivo_combobox = QComboBox()
        tipo_dispositivo_model = TiposDipositivoModel()

        marca_combobox = QComboBox()
        marca_model = MarcasModel()

        # The item's in the combobox gets updated once the model updates
        asyncio.ensure_future(
            tipo_dispositivo_model.obtener_tipos_dispositivo()
        )
        asyncio.ensure_future(marca_model.obtener_marcas())

        tipo_dispositivo_combobox.setModel(tipo_dispositivo_model)
        marca_combobox.setModel(marca_model)

        equipo_descripcion_text = QTextEdit()

        layout_equipo.addRow("Tipo de dispositivo:", tipo_dispositivo_combobox)
        layout_equipo.addRow("Marca del equipo:", marca_combobox)
        layout_equipo.addRow(
            "Descripción (opcional):", equipo_descripcion_text
        )

        self.groupbox_equipo = QGroupBox("Información del equipo")
        self.groupbox_equipo.setLayout(layout_equipo)

    def accept(self):
        super().accept()

    def obtener_orden(self):
        pass
