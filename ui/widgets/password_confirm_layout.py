from PySide6.QtWidgets import QFormLayout, QLineEdit

from constants import PASSWORD_LENGTH


class PasswordConfirmLayout(QFormLayout):
    def __init__(self):
        super().__init__()

        self._password = QLineEdit()
        self._password.setMaxLength(PASSWORD_LENGTH)
        self._password.setEchoMode(QLineEdit.Password)

        self.confirm_password = QLineEdit()
        self.confirm_password.setMaxLength(PASSWORD_LENGTH)
        self.confirm_password.setEchoMode(QLineEdit.Password)

        self.addRow(self.tr("Password:"), self._password)
        self.addRow(self.tr("Confirm password:"), self.confirm_password)

    @property
    def password(self):
        if self._password.text() == self.confirm_password.text():
            return self._password.text()
        else:
            return None
