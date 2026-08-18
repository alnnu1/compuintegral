import asyncio

from PySide6.QtWidgets import (
    QComboBox,
    QFormLayout,
    QInputDialog,
    QRadioButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
from qasync import asyncSlot

from db.models.equipo import Equipo
from db.models_qt.equipo import EquiposModel, MarcasModel, TiposDipositivoModel
from ui.widgets import ComboBoxAddButton


class EquipoWidget(QWidget):
    def __init__(self, equipos: list[Equipo] | None = None):
        super().__init__()

        self.equipos = equipos

        form_layout = QFormLayout()
        form_layout.setContentsMargins(0, 0, 0, 0)

        if equipos:
            equipo_layout = QVBoxLayout()

            equipo_nuevo_radio = QRadioButton(self.tr("Create a new device"))
            equipo_nuevo_radio.setChecked(True)
            equipo_nuevo_radio.toggled.connect(self.on_equipo_nuevo_checked)

            self.equipos_model = EquiposModel()
            self.equipos_model.cargar_equipos(equipos)

            self.equipos_combobox = QComboBox()
            self.equipos_combobox.setModel(self.equipos_model)
            self.equipos_combobox.setCurrentIndex(0)
            self.equipos_combobox.currentIndexChanged.connect(
                self.equipos_combobox_index_changed
            )

            self.equipos_combobox.setVisible(False)
            self.equipo_existente_radio = QRadioButton(
                self.tr("Use an existing device")
            )
            self.equipo_existente_radio.toggled.connect(
                self.on_equipo_existente_checked
            )

            equipo_layout.addWidget(equipo_nuevo_radio)
            equipo_layout.addWidget(self.equipo_existente_radio)
            equipo_layout.addWidget(self.equipos_combobox)

            form_layout.addRow(self.tr("Device:"), equipo_layout)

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

        self.equipo_descripcion_text = QTextEdit()

        # The items in the combobox gets updated once the model updates
        asyncio.ensure_future(self.cargar_modelos())

        form_layout.addRow(self.tr("Type of device:"), self.tipo_dispositivo_combobox)
        form_layout.addRow(self.tr("Brand of the device"), self.marca_combobox)

        # TODO: Figure out how to make the text wrap
        form_layout.addRow(
            self.tr("Description of the device (optional):"),
            self.equipo_descripcion_text,
        )

        self.setLayout(form_layout)

    async def cargar_modelos(self):
        await self.tipo_dispositivo_model.cargar_tipos_dispositivo()
        await self.marca_model.cargar_marcas()

        if self.equipos and self.equipo_existente_radio.isChecked():
            self.equipos_combobox_index_changed(self.equipos_combobox.currentIndex())

    def on_equipo_existente_checked(self, checked):
        self.equipos_combobox.setVisible(checked)
        if checked:
            self.equipos_combobox_index_changed(self.equipos_combobox.currentIndex())

    def on_equipo_nuevo_checked(self, checked):
        self.tipo_dispositivo_combobox.combobox.setCurrentIndex(-1)
        self.marca_combobox.combobox.setCurrentIndex(-1)
        self.equipo_descripcion_text.clear()

    def equipos_combobox_index_changed(self, index):
        equipo = self.equipos_model.equipos[index]
        tipo_dispositivo_id = equipo.tipo_dispositivo.tipo_dispositivo_id
        marca_id = equipo.marca.marca_id

        self.tipo_dispositivo_combobox.combobox.setCurrentIndex(
            self.tipo_dispositivo_model.find_index_by_id(tipo_dispositivo_id)
        )
        self.marca_combobox.combobox.setCurrentIndex(
            self.marca_model.find_index_by_id(marca_id)
        )

        self.equipo_descripcion_text.setText(equipo.descripcion)

    @asyncSlot()
    async def agregar_tipo_dispositivo(self):
        text, ok = QInputDialog.getText(
            self,
            self.tr("Add a new Type of Device"),
            self.tr("Insert a new type of device:"),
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
            self.tr("Add a new Brand"),
            self.tr("Insert a new brand name:"),
        )
        text = text.strip()

        if ok and text:
            await self.marca_model.crear_marca(text)
            self.marca_combobox.combobox.setCurrentIndex(
                self.marca_model.rowCount() - 1
            )

    def obtener_equipo(self):
        # Maybe is better to get the IDs instead
        tipo_dispositivo_id = self.tipo_dispositivo_model.tipos_dispositivo[
            (self.tipo_dispositivo_combobox.combobox.currentIndex())
        ].tipo_dispositivo_id
        marca_id = self.marca_model.marcas[
            (self.marca_combobox.combobox.currentIndex())
        ].marca_id
        descripcion = self.equipo_descripcion_text.toPlainText()

        if self.equipos and self.equipo_existente_radio.isChecked():
            # Should allow editing the equipo model
            equipo = self.equipos_model.equipos[self.equipos_combobox.currentIndex()]
            equipo.tipo_dispositivo_id = tipo_dispositivo_id
            equipo.marca_id = marca_id
            equipo.descripcion = descripcion
            return equipo

        return Equipo(
            tipo_dispositivo_id=tipo_dispositivo_id,
            marca_id=marca_id,
            descripcion=descripcion,
        )
