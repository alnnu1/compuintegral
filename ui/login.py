from PySide6.QtWidgets import (
    QDialog,
    QLineEdit,
    QFormLayout,
    QDialogButtonBox,
    QVBoxLayout,
)
from ui.main_window import MainWindow


class LoginForm(QDialog):

    field_maxlenght = 10

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Inicio de sesión")

        # TODO: Set a fixed or floating window by default

        user_field = QLineEdit()
        user_field.setMaxLength(self.field_maxlenght)

        password_field = QLineEdit()
        password_field.setEchoMode(QLineEdit.EchoMode.Password)
        password_field.setMaxLength(self.field_maxlenght)

        form_layout = QFormLayout()
        form_layout.addRow("Usuario:", user_field)
        form_layout.addRow("Contraseña:", password_field)

        form_buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Close | QDialogButtonBox.StandardButton.Ok
        )

        accept_button = form_buttons.button(QDialogButtonBox.StandardButton.Ok)
        accept_button.setEnabled(False)

        close_button = form_buttons.button(QDialogButtonBox.StandardButton.Close)
        close_button.clicked.connect(self.close)

        layout = QVBoxLayout(self)

        layout.addLayout(form_layout)
        layout.addWidget(form_buttons)
