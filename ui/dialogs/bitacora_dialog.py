from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QHeaderView,
    QTableView,
    QTextEdit,
    QVBoxLayout,
)
from qasync import asyncSlot

from db.models import Bitacora, Empleado, Orden
from db.models_qt import BitacorasModel


class BitacoraDialog(QDialog):
    def __init__(self, orden: Orden, empledo_actual: Empleado):
        super().__init__()
        self.setWindowTitle("Agregar Bitacora")
        layout = QVBoxLayout(self)

        self.empleado_actual = empledo_actual
        self.orden = orden

        self.bitacoras_model = BitacorasModel()
        self.bitacoras_model.cargar_bitacora(orden.bitacoras)

        tabla_bitacora = QTableView(self)
        tabla_bitacora.setWordWrap(True)
        tabla_bitacora.horizontalHeader().setStretchLastSection(True)
        tabla_bitacora.verticalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )
        tabla_bitacora.setModel(self.bitacoras_model)

        self.registro_text = QTextEdit(self)
        self.registro_text.setPlaceholderText(
            "Detalla aqui la bitacora"
        )

        registro_layout = QFormLayout()
        registro_layout.addRow("Mensaje: ", self.registro_text)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Close
        )
        buttons.accepted.connect(self.agregar_bitacora)
        buttons.rejected.connect(self.reject)

        layout.addWidget(tabla_bitacora)
        layout.addLayout(registro_layout)
        layout.addWidget(buttons)

    @asyncSlot()
    async def agregar_bitacora(self):
        registro = self.registro_text.toPlainText().strip()
        bitacora = Bitacora(
            orden_id=self.orden.orden_id,
            responsable=self.empleado_actual,
            registro=registro,
        )
        await self.bitacoras_model.agregar_bitacora(bitacora)
