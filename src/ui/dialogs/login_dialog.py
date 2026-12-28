from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QLineEdit,
    QMessageBox,
    QVBoxLayout,
)
from qasync import asyncSlot

from constants import PASSWORD_LENGTH, USER_LENGTH
from db.models.empleado import obtener_empleado_usuario


class LoginDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(self.tr("Login"))

        self.empleado = None

        self.user_field = QLineEdit()
        self.user_field.setMaxLength(USER_LENGTH)

        self.password_field = QLineEdit()
        self.password_field.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_field.setMaxLength(PASSWORD_LENGTH)

        form_layout = QFormLayout()
        form_layout.addRow(self.tr("User:"), self.user_field)
        form_layout.addRow(self.tr("Password:"), self.password_field)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Close | QDialogButtonBox.StandardButton.Ok
        )

        buttons.rejected.connect(self.close)
        buttons.accepted.connect(self.login)

        layout = QVBoxLayout(self)

        layout.addLayout(form_layout)
        layout.addWidget(buttons)

    @asyncSlot()
    async def login(self):
        user = self.user_field.text()
        password = self.password_field.text()

        self.empleado = await obtener_empleado_usuario(user)

        # Verify if the empleado exists
        if self.empleado and (
            self.empleado.es_activo and self.empleado.verify_password(password)
        ):
            self.accept()
        else:
            # Consider using a logging mechanism for failed passwords
            QMessageBox.critical(
                self,
                self.tr("User/Password are incorrect"),
                self.tr("The user or the password are incorrect"),
            )
