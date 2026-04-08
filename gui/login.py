from PySide6.QtWidgets import QDialog, QLineEdit, QFormLayout, QDialogButtonBox, QVBoxLayout

class LoginForm(QDialog):
    window_title = 'Inicio de sesión'

    user_text = 'Usuario:'
    password_text = 'Contraseña:'

    def __init__(self):
        super().__init__()
        self.setWindowTitle(self.window_title)

        user_field = QLineEdit()

        password_field = QLineEdit()
        password_field.setEchoMode(QLineEdit.EchoMode.Password)
        password_field.setPlaceholderText('hskdjsd')

        layout = QVBoxLayout(self)

        formLayout = QFormLayout()
        formLayout.addRow(self.user_text, user_field)
        formLayout.addRow(self.password_text, password_field)

        formButtons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close |
                                       QDialogButtonBox.StandardButton.Ok)

        acceptButton = formButtons.button(QDialogButtonBox.StandardButton.Ok)
        acceptButton.setEnabled(False)

        layout.addLayout(formLayout)
        layout.addWidget(formButtons)


