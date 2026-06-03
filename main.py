from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow
import qasync
import constraints

if __name__ == "__main__":

    app = QApplication()
    QApplication.setOrganizationName(constraints.application_name)

    # TODO: Check if display name is set only using setApplicationName()
    QApplication.setApplicationDisplayName(constraints.application_name)
    QApplication.setApplicationName(constraints.application_name)

    window = MainWindow()
    window.show()

    # QAsyncio: https://doc.qt.io/qtforpython-6/PySide6/QtAsyncio/index.html
    event_loop = qasync.QEventLoop()

    with event_loop:
        event_loop.run_forever()
