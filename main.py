from PySide6.QtWidgets import QApplication, QLabel
from ui.main_window import MainWindow
import constraints


if __name__ == "__main__":

    app = QApplication()
    QApplication.setOrganizationName(constraints.application_name)

    # TODO: Check if display name is set only using setApplicationName()
    QApplication.setApplicationDisplayName(constraints.application_name)

    QApplication.setApplicationName(constraints.application_name)

    window = MainWindow()
    window.show()
    app.exec()
