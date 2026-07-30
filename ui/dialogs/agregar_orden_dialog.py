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
from ui.widgets import ClienteWidget, EquipoWidget


class AgregarOrdenDialog(QDialog):
    def __init__(self, cliente_existente: Cliente = None):
        """
        Crear una orden de servicio con un cliente nuevo o con un cliente existente
        """
        super().__init__()

        self.cliente_existente = cliente_existente

        if self.cliente_existente:
            self.setWindowTitle("Agregar Orden de Servicio para un Cliente Existente")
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
        self.groupbox_cliente = QGroupBox("Información del cliente")

        self.cliente_widget = ClienteWidget(self.cliente_existente)

        layout_cliente.addWidget(self.cliente_widget)
        self.groupbox_cliente.setLayout(layout_cliente)

    def populate_equipo(self):
        layout_equipo = QVBoxLayout()
        self.groupbox_equipo = QGroupBox("Información del equipo")

        if self.cliente_existente:
            self.equipo_widget = EquipoWidget(self.cliente_existente.equipos)
        else:
            self.equipo_widget = EquipoWidget()

        layout_equipo.addWidget(self.equipo_widget)
        self.groupbox_equipo.setLayout(layout_equipo)

    def accept(self):
        super().accept()

    def obtener_orden(self):
        cliente = self.cliente_widget.obtener_cliente()
        equipo = self.equipo_widget.obtener_equipo()
        equipo.propietario = cliente

        orden = Orden(
            equipo=equipo, problema=self.orden_descripcion_text.toPlainText().strip()
        )
        return orden
