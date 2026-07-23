import asyncio

from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QGroupBox,
    QInputDialog,
    QTextEdit,
    QVBoxLayout,
)

from db.models_qt.marcas_model import MarcasModel
from db.models_qt.tipos_dispositivo_model import TiposDipositivoModel
from ui.widgets.cliente_widget import ClienteWidget
from ui.widgets.combobox_add import ComboBoxAddButton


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
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )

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

        tipo_dispositivo_combobox = ComboBoxAddButton()
        tipo_dispositivo_model = TiposDipositivoModel()
        tipo_dispositivo_combobox.add_button.clicked.connect(
            self.agregar_tipo_dispositivo
        )

        marca_combobox = ComboBoxAddButton()
        marca_model = MarcasModel()

        # The items in the combobox gets updated once the model updates
        asyncio.ensure_future(tipo_dispositivo_model.obtener_tipos_dispositivo())
        asyncio.ensure_future(marca_model.obtener_marcas())

        tipo_dispositivo_combobox.combobox.setModel(tipo_dispositivo_model)
        marca_combobox.combobox.setModel(marca_model)

        equipo_descripcion_text = QTextEdit()

        layout_equipo.addRow("Tipo de dispositivo:", tipo_dispositivo_combobox)
        layout_equipo.addRow("Marca del equipo:", marca_combobox)

        # TODO: Figure out how to make the text wrap
        layout_equipo.addRow(
            "Descripción del \nequipo (opcional):", equipo_descripcion_text
        )

        self.groupbox_equipo = QGroupBox("Información del equipo")
        self.groupbox_equipo.setLayout(layout_equipo)

    def agregar_tipo_dispositivo(self):
        text, ok = QInputDialog.getText(
            self,
            "Agregar un Tipo de Dispositivo",
            "Ingrese un nuevo tipo de dispositivo:",
        )

        new_tipo_dispositivo = text.strip()

        if ok and new_tipo_dispositivo:
            asyncio.ensure_future()

    def accept(self):
        super().accept()

    def obtener_orden(self):
        pass
