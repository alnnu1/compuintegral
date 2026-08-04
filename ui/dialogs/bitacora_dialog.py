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
        self.setWindowTitle(self.tr("Add a Log"))
        layout = QVBoxLayout(self)

        self.empleado_actual = empledo_actual
        self.orden = orden

        self.bitacoras_model = BitacorasModel()
        self.bitacoras_model.cargar_bitacora(orden.bitacoras)

        tabla_bitacora = QTableView(self)
        tabla_bitacora.setModel(self.bitacoras_model)

        tabla_bitacora.setWordWrap(True)
        tabla_bitacora.setStyleSheet("""
            QTableView::item {
                padding: 4px, 4px;
            }
        """)
        tabla_bitacora.setShowGrid(False)
        tabla_bitacora.verticalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )
        tabla_bitacora.horizontalHeader().setStretchLastSection(True)

        tabla_bitacora.horizontalHeader().sectionResized.connect(
            lambda: tabla_bitacora.resizeRowsToContents()
        )

        self.registro_text = QTextEdit(self)
        self.registro_text.setLineWrapMode(QTextEdit.LineWrapMode.FixedColumnWidth)
        self.registro_text.setLineWrapColumnOrWidth(79)
        # It doesn't show the rest of the text on line break
        self.registro_text.setPlaceholderText(
            self.tr("Type here the log")
        )

        registro_layout = QFormLayout()
        registro_layout.addRow(
            self.tr("Log:"),
            self.registro_text,
        )

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Close
        )
        buttons.accepted.connect(self.agregar_bitacora)
        buttons.rejected.connect(self.reject)

        layout.addWidget(tabla_bitacora, stretch=3)
        layout.addLayout(registro_layout, stretch=1)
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
