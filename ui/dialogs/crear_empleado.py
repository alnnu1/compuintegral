from PySide6.QtWidgets import QDialog, QFormLayout


class CrearEmpleado(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Agregar Empleado")
        form_layout = QFormLayout(self)

        form_layout.addWidget()
