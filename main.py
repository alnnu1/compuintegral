from PySide6.QtWidgets import QApplication, QLabel
from gui.login import LoginForm
import constraints

if __name__ == '__main__':

    app = QApplication()
    QApplication.setOrganizationName(constraints.application_name)

    # TODO: Check if display name is set only using the setApplicationName() function
    QApplication.setApplicationDisplayName(constraints.application_name)

    QApplication.setApplicationName(constraints.application_name)

    window = LoginForm()
    window.show()
    app.exec()

