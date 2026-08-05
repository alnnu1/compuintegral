from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QGroupBox,
    QLineEdit,
    QMessageBox,
    QVBoxLayout,
)

from constants import USER_LENGTH
from db.models import Empleado
from ui.widgets import PasswordConfirmLayout


class EmpleadoDialog(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(self.tr("Add an Employee"))
        layout = QVBoxLayout(self)

        user_layout = QFormLayout()
        self.password_layout = PasswordConfirmLayout()

        self.public_name = QLineEdit(self)
        self.public_name.setMaxLength(USER_LENGTH)
        self.username = QLineEdit(self)
        self.username.setMaxLength(USER_LENGTH)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Close
        )
        buttons.rejected.connect(self.reject)
        buttons.accepted.connect(self.obtener_empleado)

        user_layout.addRow(self.tr("Public name:"), self.public_name)
        user_layout.addRow(self.tr("Username:"), self.username)

        user_groupbox = QGroupBox(self.tr("User Information"))
        user_groupbox.setLayout(user_layout)

        password_groupbox = QGroupBox(self.tr("Password"))
        password_groupbox.setLayout(self.password_layout)

        layout.addWidget(user_groupbox)
        layout.addWidget(password_groupbox)
        layout.addStretch(1)
        layout.addWidget(buttons)

    def obtener_empleado(self):
        password = self.password_layout.password
        if password:
            empleado = Empleado(
                usuario=self.username.text(),
                nombre_publico=self.public_name.text(),
                password=self.password_layout.password,
            )
            return empleado
        else:
            QMessageBox.critical(
                self,
                self.tr("Password must be the same"),
                self.tr("The password must be the same"),
            )
