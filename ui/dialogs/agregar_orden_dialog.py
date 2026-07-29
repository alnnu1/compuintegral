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
from qasync import asyncSlot

from db.models import Cliente, Equipo, Orden
from db.models_qt.equipo import MarcasModel, TiposDipositivoModel
from ui.widgets import ClienteWidget, ComboBoxAddButton


class AgregarOrdenDialog(QDialog):
    def __init__(self, cliente_existente: Cliente = None):
        """
        Crear una orden de servicio con un cliente nuevo o con un cliente existente
        """
        super().__init__()

        self.cliente_existente = cliente_existente
        if self.cliente_existente:
            self.setWindowTitle("Agregar Orden de Servicio para un Cliente existente")
        else:
            self.setWindowTitle("Agregar Orden de Servicio")

        layout = QVBoxLayout(self)

        self.populate_cliente()
        self.populate_equipo()

        layout_orden = QFormLayout()
        groupbox_orden = QGroupBox("Orden de servicio")

        self.orden_descripcion_text = QTextEdit()
        layout_orden.addRow("Problemas e \ninstrucciones:", self.orden_descripcion_text)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )

        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        groupbox_orden.setLayout(layout_orden)

        layout.addWidget(self.groupbox_cliente)
        layout.addWidget(self.groupbox_equipo)
        layout.addWidget(groupbox_orden)
        layout.addWidget(buttons)

    def populate_cliente(self):
        layout_cliente = QVBoxLayout()

        if self.cliente_existente:
            self.cliente_widget = ClienteWidget(self.cliente_existente)
        else:
            self.cliente_widget = ClienteWidget()
            
        layout_cliente.addWidget(self.cliente_widget)

        self.groupbox_cliente = QGroupBox("Información del cliente")
        self.groupbox_cliente.setLayout(layout_cliente)

    def populate_equipo(self):
        layout_equipo = QFormLayout()

        self.tipo_dispositivo_combobox = ComboBoxAddButton()
        self.tipo_dispositivo_model = TiposDipositivoModel()
        self.tipo_dispositivo_combobox.combobox.setModel(self.tipo_dispositivo_model)
        self.tipo_dispositivo_combobox.add_button.clicked.connect(
            self.agregar_tipo_dispositivo
        )

        self.marca_combobox = ComboBoxAddButton()
        self.marca_model = MarcasModel()
        self.marca_combobox.combobox.setModel(self.marca_model)
        self.marca_combobox.add_button.clicked.connect(self.agregar_marca)

        # The items in the combobox gets updated once the model updates
        asyncio.gather(
            self.tipo_dispositivo_model.cargar_tipos_dispositivo(),
            self.marca_model.cargar_marcas(),
        )

        self.equipo_descripcion_text = QTextEdit()

        layout_equipo.addRow("Tipo de dispositivo:", self.tipo_dispositivo_combobox)
        layout_equipo.addRow("Marca del equipo:", self.marca_combobox)

        # TODO: Figure out how to make the text wrap
        layout_equipo.addRow(
            "Descripción del \nequipo (opcional):", self.equipo_descripcion_text
        )

        self.groupbox_equipo = QGroupBox("Información del equipo")
        self.groupbox_equipo.setLayout(layout_equipo)

    @asyncSlot()
    async def agregar_tipo_dispositivo(self):
        text, ok = QInputDialog.getText(
            self,
            "Agregar un Tipo de Dispositivo",
            "Ingrese un nuevo tipo de dispositivo:",
        )
        text = text.strip()

        if ok and text:
            # Add the current model to the session and assign an ID to it, it also adds
            # the model to the combobox, values can't be duplicates
            await self.tipo_dispositivo_model.crear_tipo_dispositivo(text)
            self.tipo_dispositivo_combobox.combobox.setCurrentIndex(
                self.tipo_dispositivo_model.rowCount() - 1
            )

    @asyncSlot()
    async def agregar_marca(self):
        text, ok = QInputDialog.getText(
            self,
            "Agregar una marca",
            "Ingrese una nueva marca:",
        )
        text = text.strip()

        if ok and text:
            await self.marca_model.crear_marca(text)
            self.marca_combobox.combobox.setCurrentIndex(
                self.marca_model.rowCount() - 1
            )

    def accept(self):
        super().accept()

    def obtener_orden(self):
        # Return the existing client if it was provided, otherwise use the values at
        # cliente_widget
        if self.cliente_existente:
            cliente = self.cliente_existente
        else:
            cliente = Cliente(
                nombre=self.cliente_widget.nombre, telefono=self.cliente_widget.telefono
            )

        tipo_dispositivo = self.tipo_dispositivo_model.tipos_dispositivo[
            (self.tipo_dispositivo_combobox.combobox.currentIndex())
        ]
        marca = self.marca_model.marcas[(self.marca_combobox.combobox.currentIndex())]
        equipo = Equipo(
            propietario=cliente,
            tipo_dispositivo=tipo_dispositivo,
            marca=marca,
            descripcion=self.equipo_descripcion_text.toPlainText().strip(),
        )
        orden = Orden(
            equipo=equipo, problema=self.orden_descripcion_text.toPlainText().strip()
        )
        return orden
