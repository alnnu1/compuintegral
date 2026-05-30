from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow
import PySide6.QtAsyncio as QtAsyncio
import constraints

if __name__ == "__main__":

    app = QApplication()
    QApplication.setOrganizationName(constraints.application_name)

    # TODO: Check if display name is set only using setApplicationName()
    QApplication.setApplicationDisplayName(constraints.application_name)
    QApplication.setApplicationName(constraints.application_name)

    window = MainWindow()
    window.show()

    # Use Qt's implementation of asyncio to run the thread
    # https://doc.qt.io/qtforpython-6/PySide6/QtAsyncio/index.html
    QtAsyncio.run()
