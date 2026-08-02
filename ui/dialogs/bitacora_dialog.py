from PySide6.QtWidgets import (
    QDialog,
    QFormLayout,
    QTableView,
    QTextEdit,
    QVBoxLayout,
)

from db.models import Orden
from db.models_qt import BitacorasModel


class BitacoraDialog(QDialog):
    def __init__(self, orden: Orden):
        super().__init__()
        self.setWindowTitle("Agregar Bitacora")
        layout = QVBoxLayout(self)

        bitacoras_model = BitacorasModel()
        bitacoras_model.cargar_bitacora(orden.bitacoras)
        tabla_bitacora = QTableView(self)
        tabla_bitacora.setModel(bitacoras_model)

        self.registro_text = QTextEdit(self)
        self.registro_text.setPlaceholderText("Detalles de su registro...")

        registro_layout = QFormLayout()
        registro_layout.addRow("Mensaje: ", self.registro_text)

        layout.addWidget(tabla_bitacora)
        layout.addLayout(registro_layout)
