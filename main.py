from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow
from qasync import QEventLoop
from constants import APPLICATION_NAME
from db.create_db import create_db
import asyncio

if __name__ == "__main__":
    app = QApplication()

    # TODO: Check if display name is set only using setApplicationName()
    QApplication.setApplicationDisplayName(APPLICATION_NAME)
    QApplication.setOrganizationName(APPLICATION_NAME)
    QApplication.setApplicationName(APPLICATION_NAME)

    asyncio.run(create_db())

    # QAsyncio: https://doc.qt.io/qtforpython-6/PySide6/QtAsyncio/index.html
    event_loop = QEventLoop(app)
    asyncio.set_event_loop(event_loop)

    window = MainWindow()
    window.show()

    app.aboutToQuit.connect(window.close_app)

    with event_loop:
        event_loop.run_forever()
