from PySide6.QtWidgets import QApplication
import PySide6.QtAsyncio as QtAsyncio
from ui.main_window import MainWindow
import constraints

# TODO: Figure out a way to authenticate either using the same connection string 
# for every user, or using a different user and authentication based on 
# mariadb users, or using a authentication service


if __name__ == "__main__":

    app = QApplication()
    QApplication.setOrganizationName(constraints.application_name)

    # TODO: Check if display name is set only using setApplicationName()
    QApplication.setApplicationDisplayName(constraints.application_name)
    QApplication.setApplicationName(constraints.application_name)

    window = MainWindow()
    window.show()

    # Use asyncio to run the thread
    # https://doc.qt.io/qtforpython-6/PySide6/QtAsyncio/index.html
    QtAsyncio.run()
