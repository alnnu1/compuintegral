from PySide6.QtWidgets import (
    QDialog,
    QLineEdit,
    QFormLayout,
    QDialogButtonBox,
    QVBoxLayout,
)
from ui.main_window import MainWindow


class LoginForm(QDialog):
    window_title = "Inicio de sesión"

    user_text = "Usuario:"
    password_text = "Contraseña:"

    field_maxlenght = 10

    def __init__(self):
        super().__init__()
        self.setWindowTitle(self.window_title)

        # TODO: Set a fixed or floating window by default

        user_field = QLineEdit()
        user_field.setMaxLength(self.field_maxlenght)

        password_field = QLineEdit()
        password_field.setEchoMode(QLineEdit.EchoMode.Password)
        password_field.setMaxLength(self.field_maxlenght)

        formLayout = QFormLayout()
        formLayout.addRow(self.user_text, user_field)
        formLayout.addRow(self.password_text, password_field)

        formButtons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Close | QDialogButtonBox.StandardButton.Ok
        )

        acceptButton = formButtons.button(QDialogButtonBox.StandardButton.Ok)
        acceptButton.setEnabled(False)

        closeButton = formButtons.button(QDialogButtonBox.StandardButton.Close)
        closeButton.clicked.connect(self.close)

        layout = QVBoxLayout(self)

        layout.addLayout(formLayout)
        layout.addWidget(formButtons)
