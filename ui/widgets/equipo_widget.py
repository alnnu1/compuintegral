import asyncio

from PySide6.QtWidgets import (
    QFormLayout,
    QInputDialog,
    QRadioButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
from qasync import asyncSlot

from db.models.equipo import Equipo
from db.models_qt.equipo import MarcasModel, TiposDipositivoModel
from ui.widgets import ComboBoxAddButton


class EquipoWidget(QWidget):
    def __init__(self, equipos: list[Equipo] | None = None):
        super().__init__()

        self.equipos = equipos

        layout_equipo = QFormLayout()
        layout_equipo.setContentsMargins(0, 0, 0, 0)

        layout_equipos = QVBoxLayout()
        equipo_nuevo = QRadioButton("Crear un equipo nuevo")
        equipo_existente = QRadioButton("Usar un equipo existente")
        layout_equipos.addWidget(equipo_nuevo)
        layout_equipos.addWidget(equipo_existente)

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

        layout_equipo.addRow("Equipo: ", layout_equipos)
        layout_equipo.addRow("Tipo de dispositivo:", self.tipo_dispositivo_combobox)
        layout_equipo.addRow("Marca del equipo:", self.marca_combobox)

        # TODO: Figure out how to make the text wrap
        layout_equipo.addRow(
            "Descripción del \nequipo (opcional):", self.equipo_descripcion_text
        )

        self.setLayout(layout_equipo)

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

    def obtener_equipo(self):
        tipo_dispositivo = self.tipo_dispositivo_model.tipos_dispositivo[
            (self.tipo_dispositivo_combobox.combobox.currentIndex())
        ]
        marca = self.marca_model.marcas[(self.marca_combobox.combobox.currentIndex())]
        descripcion = self.equipo_descripcion_text.toPlainText().strip()
        if not descripcion:
            descripcion = None

        if self.equipos:
            pass

        return Equipo(
            tipo_dispositivo=tipo_dispositivo, marca=marca, descripcion=descripcion
        )
